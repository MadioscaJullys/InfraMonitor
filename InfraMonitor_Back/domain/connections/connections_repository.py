from sqlalchemy.orm import Session
from sqlalchemy import text
from domain.connections.connections_model import Connection

def create_connection(db: Session, data: dict):
    conn = Connection(**data)
    db.add(conn)
    db.commit()
    db.refresh(conn)
    return conn

def get_all_connections(db: Session):
    return db.query(Connection).all()

def get_connections_by_device(db: Session, device_id: int):
    return db.query(Connection).filter(
        (Connection.device_origem == device_id) | (Connection.device_destino == device_id)
    ).all()

def delete_connection(db: Session, id: int):
    conn = db.query(Connection).filter(Connection.id == id).first()
    if not conn:
        return False
    db.delete(conn)
    db.commit()

    try:
        db.execute(text("SELECT setval(pg_get_serial_sequence('connections','id'), COALESCE((SELECT MAX(id) FROM connections), 0));"))
        db.commit()
    except Exception:
        db.rollback()

    return True
