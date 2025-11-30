from sqlalchemy.orm import Session
from . import monitoringMetrics_repository
from domain.devices.devices_repository import get_device_by_id

def register_metric(db: Session, data: dict):
    device = get_device_by_id(db, data["device_id"])
    if not device:
        raise ValueError("Dispositivo não encontrado.")
    return monitoringMetrics_repository.create_metric(db, data)

def list_metrics(db: Session):
    return monitoringMetrics_repository.get_all_metrics(db)

def list_metrics_by_device(db: Session, device_id: int):
    return monitoringMetrics_repository.get_metrics_by_device(db, device_id)
