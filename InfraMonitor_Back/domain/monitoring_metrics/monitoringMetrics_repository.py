from sqlalchemy.orm import Session
from sqlalchemy import text
from .monitoringMetrics_model import Metric

def create_metric(db: Session, data: dict):
    metric = Metric(**data)
    db.add(metric)
    db.commit()
    db.refresh(metric)
    return metric

def get_all_metrics(db: Session):
    return db.query(Metric).all()

def get_metrics_by_device(db: Session, device_id: int):
    return db.query(Metric).filter(Metric.device_id == device_id).all()


def delete_metric(db: Session, id: int):
    metric = db.query(Metric).filter(Metric.id == id).first()
    if not metric:
        return False
    db.delete(metric)
    db.commit()

    try:
        db.execute(text("SELECT setval(pg_get_serial_sequence('metrics','id'), COALESCE((SELECT MAX(id) FROM metrics), 0));"))
        db.commit()
    except Exception:
        db.rollback()

    return True
