from sqlalchemy.orm import Session
from domain.devices import devices_repository

def create_device(db: Session, data: dict):
    # Converter IPv4Address/IPv6Address para string antes de passar para o repositório
    ip_str = str(data["ip"])
    existing = devices_repository.get_device_by_ip(db, ip_str)
    if existing:
        raise ValueError("Já existe um dispositivo com este IP.")
    
    # Converter o IP para string no dict também
    data["ip"] = ip_str
    return devices_repository.create_device(db, data)

def list_devices(db: Session):
    return devices_repository.get_all_devices(db)

def get_device(db: Session, id: int):
    device = devices_repository.get_device_by_id(db, id)
    if not device:
        raise ValueError("Dispositivo não encontrado.")
    return device

def update_device(db: Session, id: int, data: dict):
    # Converter IPv4Address/IPv6Address para string antes de passar para o repositório
    if "ip" in data and data["ip"] is not None:
        data["ip"] = str(data["ip"])
    updated = devices_repository.update_device(db, id, data)
    if not updated:
        raise ValueError("Dispositivo não encontrado.")
    return updated

def delete_device(db: Session, id: int):
    success = devices_repository.delete_device(db, id)
    if not success:
        raise ValueError("Dispositivo não encontrado.")
    return True
