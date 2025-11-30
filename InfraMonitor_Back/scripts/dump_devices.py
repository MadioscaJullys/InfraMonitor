from database import SessionLocal
from domain.devices.devices_model import Device


def dump_devices():
    db = SessionLocal()
    try:
        devs = db.query(Device).all()
        for d in devs:
            print(d.id, d.hostname, d.ip, d.ativo)
    finally:
        db.close()

if __name__ == '__main__':
    dump_devices()
