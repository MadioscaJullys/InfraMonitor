from database import SessionLocal
from domain.devices.devices_repository import get_device_by_id, delete_device

def main(device_id: int):
    db = SessionLocal()
    try:
        dev = get_device_by_id(db, device_id)
        print('before:', bool(dev), getattr(dev, 'id', None))
        ok = delete_device(db, device_id)
        print('delete returned:', ok)
        dev2 = get_device_by_id(db, device_id)
        print('after:', bool(dev2))
    except Exception as e:
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == '__main__':
    import sys
    if len(sys.argv) < 2:
        print('Usage: python test_delete_device.py <id>')
        sys.exit(2)
    main(int(sys.argv[1]))
