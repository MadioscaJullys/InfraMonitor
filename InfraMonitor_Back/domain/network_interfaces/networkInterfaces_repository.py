from sqlalchemy.orm import Session
from sqlalchemy import text
from domain.network_interfaces.networkInterfaces_model import NetworkInterface

def create_interface(db: Session, data: dict):
    iface = NetworkInterface(**data)
    db.add(iface)
    db.commit()
    db.refresh(iface)
    return iface

def get_all_interfaces(db: Session):
    return db.query(NetworkInterface).all()

def get_interfaces_by_device(db: Session, device_id: int):
    return db.query(NetworkInterface).filter(NetworkInterface.device_id == device_id).all()

def update_interface(db: Session, id: int, data: dict):
    iface = db.query(NetworkInterface).filter(NetworkInterface.id == id).first()
    if not iface:
        return None
    for k, v in data.items():
        setattr(iface, k, v)
    db.commit()
    db.refresh(iface)
    return iface

def delete_interface(db: Session, id: int):
    iface = db.query(NetworkInterface).filter(NetworkInterface.id == id).first()
    if not iface:
        return False
    db.delete(iface)
    db.commit()

    try:
        db.execute(text("SELECT setval(pg_get_serial_sequence('network_interfaces','id'), COALESCE((SELECT MAX(id) FROM network_interfaces), 0));"))
        db.commit()
    except Exception:
        db.rollback()

    return True
