from sqlalchemy.orm import Session
from sqlalchemy import text
from domain.devices.devices_model import Device
from domain.alerts.alerts_model import Alert
from domain.logs.logs_model import EventLog
from domain.monitoring_metrics.monitoringMetrics_model import Metric
from domain.network_interfaces.networkInterfaces_model import NetworkInterface
from domain.connections.connections_model import Connection

def create_device(db: Session, data: dict):
    device = Device(**data)
    db.add(device)
    db.commit()
    db.refresh(device)
    return device

def get_device_by_id(db: Session, id: int):
    return db.query(Device).filter(Device.id == id).first()

def get_device_by_ip(db: Session, ip: str):
    return db.query(Device).filter(Device.ip == ip).first()

def get_all_devices(db: Session):
    return db.query(Device).all()

def update_device(db: Session, id: int, data: dict):
    device = get_device_by_id(db, id)
    if not device:
        return None
    for key, value in data.items():
        setattr(device, key, value)
    db.commit()
    db.refresh(device)
    return device

def delete_device(db: Session, id: int):
    device = get_device_by_id(db, id)
    if not device:
        return False
    # Remove dependent records that reference this device to avoid FK violations.
    try:
        db.query(Alert).filter(Alert.device_id == id).delete(synchronize_session=False)
        db.query(EventLog).filter(EventLog.device_id == id).delete(synchronize_session=False)
        db.query(Metric).filter(Metric.device_id == id).delete(synchronize_session=False)
        db.query(NetworkInterface).filter(NetworkInterface.device_id == id).delete(synchronize_session=False)
        db.query(Connection).filter((Connection.device_origem == id) | (Connection.device_destino == id)).delete(synchronize_session=False)
        db.commit()
    except Exception:
        db.rollback()

    db.delete(device)
    db.commit()

    # After deleting rows, reset the Postgres sequence so new inserts use max(id)+1.
    # This avoids gaps when you want the serial to continue from the current max.
    try:
        db.execute(text("SELECT setval(pg_get_serial_sequence('devices','id'), COALESCE((SELECT MAX(id) FROM devices), 0));"))
        db.commit()
    except Exception:
        # If the DB doesn't support sequences (e.g., SQLite) or the command fails,
        # ignore the error and keep application behavior unchanged.
        db.rollback()

    return True
