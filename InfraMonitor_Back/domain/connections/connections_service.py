from sqlalchemy.orm import Session
from domain.connections import connections_repository
from domain.devices.devices_repository import get_device_by_id

def create_connection(db: Session, data: dict):
    origem = get_device_by_id(db, data["device_origem"])
    destino = get_device_by_id(db, data["device_destino"])
    if not origem or not destino:
        raise ValueError("Um dos dispositivos informados não existe.")
    return connections_repository.create_connection(db, data)

def list_connections(db: Session):
    return connections_repository.get_all_connections(db)

def list_by_device(db: Session, device_id: int):
    return connections_repository.get_connections_by_device(db, device_id)

def delete_connection(db: Session, id: int):
    success = connections_repository.delete_connection(db, id)
    if not success:
        raise ValueError("Conexão não encontrada.")
    return True
