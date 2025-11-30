from sqlalchemy.orm import Session
from sqlalchemy import text
from domain.logs.logs_model import EventLog

def create_log(db: Session, data: dict):
    log = EventLog(**data)
    db.add(log)
    db.commit()
    db.refresh(log)
    return log

def get_all_logs(db: Session):
    return db.query(EventLog).order_by(EventLog.data_hora.desc()).all()


def delete_log(db: Session, id: int):
    log = db.query(EventLog).filter(EventLog.id == id).first()
    if not log:
        return False
    db.delete(log)
    db.commit()

    try:
        db.execute(text("SELECT setval(pg_get_serial_sequence('event_logs','id'), COALESCE((SELECT MAX(id) FROM event_logs), 0));"))
        db.commit()
    except Exception:
        db.rollback()

    return True
