from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from domain.devices import devices_schema, devices_service
from database import get_db

router = APIRouter(prefix="/devices", tags=["Devices"])

@router.post("/", response_model=devices_schema.DeviceResponse, status_code=status.HTTP_201_CREATED)
def create_device(device: devices_schema.DeviceCreate, db: Session = Depends(get_db)):
    try:
        return devices_service.create_device(db, device.dict())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[devices_schema.DeviceResponse])
def list_devices(db: Session = Depends(get_db)):
    return devices_service.list_devices(db)

@router.get("/{id}", response_model=devices_schema.DeviceResponse)
def get_device(id: int, db: Session = Depends(get_db)):
    try:
        return devices_service.get_device(db, id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/{id}", response_model=devices_schema.DeviceResponse)
def update_device(id: int, device: devices_schema.DeviceUpdate, db: Session = Depends(get_db)):
    try:
        # Enviar apenas os campos que foram realmente informados pelo cliente
        return devices_service.update_device(db, id, device.dict(exclude_unset=True))
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_device(id: int, db: Session = Depends(get_db)):
    try:
        devices_service.delete_device(db, id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
