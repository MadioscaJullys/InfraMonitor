# core/monitor.py
import asyncio
import subprocess
import re
from datetime import datetime
from sqlalchemy.orm import Session
from database import SessionLocal
from domain.devices.devices_model import Device
from domain.monitoring_metrics.monitoringMetrics_repository import create_metric
from domain.alerts.alerts_repository import create_alert
from domain.logs.logs_repository import create_log

async def ping_devices():
    while True:
        db: Session = SessionLocal()
        devices = db.query(Device).all()

        for dev in devices:
            try:
                result = subprocess.run(
                    ["ping", "-n", "1", "-w", "1000", dev.ip],
                    stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
                )
                out = result.stdout or ""
                # Determine online/offline
                if result.returncode == 0 or "TTL=" in out.upper():
                    status = "online"
                    # try to parse latency in ms
                    m = re.search(r"time(?:=|<)\s*(\d+)", out, re.IGNORECASE)
                    if not m:
                        m = re.search(r"(\d+)ms", out, re.IGNORECASE)
                    latency_ms = float(m.group(1)) if m else 0.0
                else:
                    status = "offline"
                    latency_ms = 0.0
            except Exception:
                status = "offline"
                latency_ms = 0.0

            # cria registro de métrica com latência (valor em ms)
            try:
                create_metric(db, {
                    "device_id": dev.id,
                    "tipo": "ping",
                    "valor": float(latency_ms),
                    "data_hora": datetime.utcnow(),
                })
            except Exception:
                pass

            # Determina estado atual booleano
            is_online = (status == "online")

            # Gera logs/alertas apenas quando houver mudança de estado
            try:
                if not is_online and dev.ativo:
                    # passou a ficar offline
                    create_alert(db, {
                        "device_id": dev.id,
                        "tipo": "offline",
                        "mensagem": f"Dispositivo {dev.hostname} não respondeu ao ping.",
                    })
                    create_log(db, {
                        "evento": f"Falha ao pingar {dev.hostname}",
                        "tipo": "erro",
                        "device_id": dev.id,
                    })
                elif is_online and not dev.ativo:
                    # voltou a ficar online
                    create_alert(db, {
                        "device_id": dev.id,
                        "tipo": "online",
                        "mensagem": f"Dispositivo {dev.hostname} voltou a responder ao ping.",
                    })
                    create_log(db, {
                        "evento": f"Device {dev.hostname} voltou online",
                        "tipo": "info",
                        "device_id": dev.id,
                    })
                else:
                    # estado sem alterações: apenas log de rotina
                    create_log(db, {
                        "evento": f"Ping {dev.hostname}: {latency_ms} ms",
                        "tipo": "info",
                        "device_id": dev.id,
                    })
            except Exception:
                # non-fatal: continue
                pass

            # Atualizar status atual no banco (sempre)
            try:
                dev.ativo = is_online
                db.commit()
            except Exception:
                db.rollback()

        db.close()
        await asyncio.sleep(30)  # repete a cada 30 segundos