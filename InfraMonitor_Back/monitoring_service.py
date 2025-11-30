import asyncio
import platform
import subprocess
from datetime import datetime, timezone
from time import sleep

from database import SessionLocal
from domain.devices.devices_model import Device
from domain.monitoring_metrics.monitoringMetrics_repository import create_metric
from domain.alerts import alerts_repository
from domain.alerts.alerts_repository import create_alert
from domain.logs.logs_repository import create_log


# ==========================================================
# FUNÇÃO DE PING UNIVERSAL
# ==========================================================
def ping_device(ip: str) -> bool:
    param = "-n" if platform.system().lower() == "windows" else "-c"

    try:
        result = subprocess.run(
            ["ping", param, "1", ip],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=2,
            text=True,
        )
        out = result.stdout or ""
        return result.returncode == 0 or ("ttl=" in out.lower())
    except Exception:
        return False


# ==========================================================
# GERAR ALERTA
# ==========================================================
def create_alert_sync(db, device_id: int, message: str, tipo: str = "ping"):
    # repository expects a dict
    return create_alert(db, {
        "device_id": device_id,
        "tipo": tipo,
        "mensagem": message,
        "data_hora": datetime.now(timezone.utc),
    })


# ==========================================================
# GERAR LOG
# ==========================================================
def create_log_sync(db, tipo: str, evento: str, device_id: int | None = None):
    return create_log(db, {
        "evento": evento,
        "tipo": tipo,
        "device_id": device_id,
        "data_hora": datetime.now(timezone.utc),
    })


# ==========================================================
# COLETAR MÉTRICAS + REGRAS DE NEGÓCIO
# ==========================================================
def collect_metrics_sync(db, device: Device, state: dict):
    """Collect a ping metric and apply stateful rules.

    `state` is a dict per-device storing temporary counters like `fail_count`.
    """
    status = ping_device(device.ip)

    # Registrar métrica (valor: 1.0=online, 0.0=offline)
    try:
        create_metric(db, {
            "device_id": device.id,
            "tipo": "ping",
            "valor": 1.0 if status else 0.0,
            "data_hora": datetime.now(timezone.utc),
        })
    except Exception:
        pass

    # Note: do NOT create a log for every metric collection to avoid noisy logs.
    # Logs will be created only on transition events (offline after threshold, and resume).

    # State initialization
    fail_count = state.get("fail_count", 0)

    if status:
        # reset failure counter
        if fail_count != 0:
            state["fail_count"] = 0

        # If there is an open offline alert, resolve it (C)
        try:
            alerts = alerts_repository.get_alerts_by_device(db, device.id)
            for a in alerts:
                if a.tipo == "offline" and a.status == "aberto":
                    try:
                        alerts_repository.update_alert_status(db, a.id, "resolvido")
                    except Exception:
                        pass
                    try:
                        create_log_sync(db, "info", f"Alerta {a.id} resolvido automaticamente: device voltou online", device.id)
                    except Exception:
                        pass
        except Exception:
            pass

        # If device was marked inactive, mark it active (C)
        if not device.ativo:
            try:
                device.ativo = True
                db.add(device)
                db.commit()
            except Exception:
                db.rollback()

    else:
        # failed ping: increment counter and only create alert after threshold (B)
        fail_count += 1
        state["fail_count"] = fail_count

        if fail_count >= 3:
            # create offline alert only if there is no open one (A)
            try:
                # check if an open offline alert already exists for this device
                existing_offline = None
                try:
                    alerts = alerts_repository.get_alerts_by_device(db, device.id)
                    for a in alerts:
                        if a.tipo == "offline" and a.status == "aberto":
                            existing_offline = a
                            break
                except Exception:
                    existing_offline = None

                if not existing_offline:
                    created = create_alert(db, {
                        "device_id": device.id,
                        "tipo": "offline",
                        "mensagem": f"Dispositivo {device.hostname} não respondeu ao ping.",
                        "data_hora": datetime.now(timezone.utc),
                    })

                    # single log for the offline transition
                    try:
                        create_log_sync(db, "warning", f"Dispositivo {device.hostname} identificado como offline: alerta {created.id} gerado", device.id)
                    except Exception:
                        pass
            except Exception:
                pass

            # mark device as inactive if it was active
            if device.ativo:
                try:
                    device.ativo = False
                    db.add(device)
                    db.commit()
                except Exception:
                    db.rollback()


# ==========================================================
# LOOP CONTÍNUO DE MONITORAMENTO
# ==========================================================
def monitoring_loop_sync(interval=30):
    # per-device transient state
    device_state: dict[int, dict] = {}

    while True:
        db = SessionLocal()
        try:
            devices = db.query(Device).all()
            for device in devices:
                st = device_state.setdefault(device.id, {"fail_count": 0})
                collect_metrics_sync(db, device, st)
        finally:
            db.close()

        sleep(interval)


def start_background_monitoring(interval=30):
    # Run the blocking monitoring loop in a background thread so it doesn't block the event loop
    asyncio.create_task(asyncio.to_thread(monitoring_loop_sync, interval))
