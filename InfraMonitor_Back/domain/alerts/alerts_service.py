from sqlalchemy.orm import Session
from domain.alerts import alerts_repository

def create_alert(db: Session, data: dict):
    return alerts_repository.create_alert(db, data)

def list_alerts(db: Session, status: str | None = None, limit: int | None = None, offset: int | None = None):
    return alerts_repository.get_alerts(db, status=status, limit=limit, offset=offset)

def list_alerts_by_device(db: Session, device_id: int):
    return alerts_repository.get_alerts_by_device(db, device_id)

def update_alert_status(db: Session, id: int, status: str):
    updated = alerts_repository.update_alert_status(db, id, status)
    if not updated:
        raise ValueError("Alerta não encontrado.")
    return updated
