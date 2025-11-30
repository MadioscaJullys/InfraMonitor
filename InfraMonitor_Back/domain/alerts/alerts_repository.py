from sqlalchemy.orm import Session
from sqlalchemy import text
from domain.alerts.alerts_model import Alert

def create_alert(db: Session, data: dict):
    # Normalize payload and avoid creating duplicate open alerts for same device/tipo
    payload = dict(data)
    mensagem = payload.get("mensagem") or payload.get("message") or "Alerta gerado"
    payload["mensagem"] = mensagem
    payload.setdefault("tipo", payload.get("tipo", "ping"))

    # If there is already an open alert for this device and tipo, return it instead
    existing = db.query(Alert).filter(
        Alert.device_id == payload.get("device_id"),
        Alert.tipo == payload.get("tipo"),
        Alert.status == "aberto"
    ).first()

    if existing:
        return existing

    alert = Alert(**payload)
    db.add(alert)
    db.commit()
    db.refresh(alert)
    return alert

def get_all_alerts(db: Session):
    return db.query(Alert).all()


def get_alerts(db: Session, status: str | None = None, limit: int | None = None, offset: int | None = None):
    """Return alerts optionally filtered by status and paginated (ordered by data_hora desc)."""
    q = db.query(Alert)
    if status:
        q = q.filter(Alert.status == status)

    # newest first
    q = q.order_by(Alert.data_hora.desc())

    if offset:
        q = q.offset(offset)
    if limit:
        q = q.limit(limit)

    return q.all()

def get_alerts_by_device(db: Session, device_id: int):
    return db.query(Alert).filter(Alert.device_id == device_id).all()

def update_alert_status(db: Session, id: int, status: str):
    alert = db.query(Alert).filter(Alert.id == id).first()
    if not alert:
        return None
    alert.status = status
    db.commit()
    db.refresh(alert)
    return alert


def delete_alert(db: Session, id: int):
    alert = db.query(Alert).filter(Alert.id == id).first()
    if not alert:
        return False
    db.delete(alert)
    db.commit()

    try:
        db.execute(text("SELECT setval(pg_get_serial_sequence('alerts','id'), COALESCE((SELECT MAX(id) FROM alerts), 0));"))
        db.commit()
    except Exception:
        db.rollback()

    return True
