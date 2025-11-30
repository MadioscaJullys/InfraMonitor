"""Small helper to mark a device as offline by IP or mark all devices offline.

Usage:
  poetry run python scripts/mark_device_offline.py --ip 10.3.0.15
  poetry run python scripts/mark_device_offline.py --all
"""
import argparse
from database import SessionLocal
from domain.devices.devices_model import Device


def mark_offline(ip: str | None, mark_all: bool = False):
    db = SessionLocal()
    try:
        if mark_all:
            devices = db.query(Device).all()
            for d in devices:
                d.ativo = False
            db.commit()
            print(f"Marked {len(devices)} devices as offline")
            return

        if not ip:
            print("Provide --ip or --all")
            return

        dev = db.query(Device).filter(Device.ip == ip).first()
        if not dev:
            print(f"No device found with ip {ip}")
            return
        dev.ativo = False
        db.commit()
        print(f"Device {dev.hostname} ({dev.ip}) marked offline")
    finally:
        db.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ip", help="IP of device to mark offline")
    parser.add_argument("--all", action="store_true", help="Mark all devices offline")
    args = parser.parse_args()
    mark_offline(args.ip, args.all)


if __name__ == "__main__":
    main()
