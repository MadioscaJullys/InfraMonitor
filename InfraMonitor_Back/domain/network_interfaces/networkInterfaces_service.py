from sqlalchemy.orm import Session
from domain.network_interfaces import networkInterfaces_repository

def create_interface(db: Session, data: dict):
    return networkInterfaces_repository.create_interface(db, data)

def list_interfaces(db: Session):
    return networkInterfaces_repository.get_all_interfaces(db)

def list_by_device(db: Session, device_id: int):
    return networkInterfaces_repository.get_interfaces_by_device(db, device_id)

def update_interface(db: Session, id: int, data: dict):
    updated = networkInterfaces_repository.update_interface(db, id, data)
    if not updated:
        raise ValueError("Interface não encontrada.")
    return updated

def delete_interface(db: Session, id: int):
    success = networkInterfaces_repository.delete_interface(db, id)
    if not success:
        raise ValueError("Interface não encontrada.")
    return True
