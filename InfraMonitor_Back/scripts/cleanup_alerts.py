from database import SessionLocal
import domain.devices.devices_model
from domain.alerts.alerts_model import Alert
from sqlalchemy import and_


def cleanup_open_alerts():
    db = SessionLocal()
    try:
        # find open alerts grouped by device_id and tipo
        alerts = db.query(Alert).filter(Alert.status == 'aberto').order_by(Alert.device_id, Alert.tipo, Alert.data_hora.desc()).all()
        seen = set()
        changed = 0
        for a in alerts:
            key = (a.device_id, a.tipo)
            if key in seen:
                # mark older duplicates as resolved
                a.status = 'resolvido'
                db.add(a)
                changed += 1
            else:
                seen.add(key)
        if changed:
            db.commit()
        print(f"Marked {changed} duplicate open alerts as 'resolvido'.")
    finally:
        db.close()

if __name__ == '__main__':
    cleanup_open_alerts()
