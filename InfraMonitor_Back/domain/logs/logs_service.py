from sqlalchemy.orm import Session
from domain.logs import logs_repository

def create_log(db: Session, data: dict):
    return logs_repository.create_log(db, data)

def list_logs(db: Session):
    return logs_repository.get_all_logs(db)

def registrar_evento(db: Session, evento: str, device_id: int = None):
    tipo = "info"
    if "falha" in evento.lower() or "erro" in evento.lower():
        tipo = "erro"
    elif "aviso" in evento.lower():
        tipo = "aviso"

    return logs_repository.create_log(db, {
        "evento": evento,
        "tipo": tipo,
        "device_id": device_id,
    })
