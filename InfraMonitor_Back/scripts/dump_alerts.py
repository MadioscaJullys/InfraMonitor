from database import SessionLocal
# ensure other models are imported so SQLAlchemy mappers are configured
import domain.devices.devices_model
from domain.alerts.alerts_model import Alert

def dump_alerts():
    db = SessionLocal()
    try:
        alerts = db.query(Alert).all()
        print(f"DB alerts count: {len(alerts)}")
        for a in alerts:
            print(a.id, a.device_id, a.tipo, repr(a.mensagem), a.status, a.data_hora)
    finally:
        db.close()

if __name__ == '__main__':
    dump_alerts()
