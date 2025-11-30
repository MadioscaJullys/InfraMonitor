from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from domain.network_interfaces import networkInterfaces_schema, networkInterfaces_service
from database import get_db

router = APIRouter(prefix="/interfaces", tags=["Network Interfaces"])

@router.post("/", response_model=networkInterfaces_schema.InterfaceResponse, status_code=status.HTTP_201_CREATED)
def create_interface(interface: networkInterfaces_schema.InterfaceCreate, db: Session = Depends(get_db)):
    return networkInterfaces_service.create_interface(db, interface.dict())

@router.get("/", response_model=list[networkInterfaces_schema.InterfaceResponse])
def list_interfaces(db: Session = Depends(get_db)):
    return networkInterfaces_service.list_interfaces(db)

@router.get("/device/{device_id}", response_model=list[networkInterfaces_schema.InterfaceResponse])
def list_interfaces_by_device(device_id: int, db: Session = Depends(get_db)):
    return networkInterfaces_service.list_by_device(db, device_id)

@router.put("/{id}", response_model=networkInterfaces_schema.InterfaceResponse)
def update_interface(id: int, interface: networkInterfaces_schema.InterfaceCreate, db: Session = Depends(get_db)):
    try:
        return networkInterfaces_service.update_interface(db, id, interface.dict())
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_interface(id: int, db: Session = Depends(get_db)):
    try:
        networkInterfaces_service.delete_interface(db, id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
