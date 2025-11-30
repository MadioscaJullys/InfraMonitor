from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from domain.connections import connections_schema, connections_service
from database import get_db

router = APIRouter(prefix="/connections", tags=["Connections"])

@router.post("/", response_model=connections_schema.ConnectionResponse, status_code=status.HTTP_201_CREATED)
def create_connection(connection: connections_schema.ConnectionCreate, db: Session = Depends(get_db)):
    try:
        return connections_service.create_connection(db, connection.dict())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[connections_schema.ConnectionResponse])
def list_connections(db: Session = Depends(get_db)):
    return connections_service.list_connections(db)

@router.get("/device/{device_id}", response_model=list[connections_schema.ConnectionResponse])
def list_by_device(device_id: int, db: Session = Depends(get_db)):
    return connections_service.list_by_device(db, device_id)

@router.delete("/{connection_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_connection(connection_id: int, db: Session = Depends(get_db)):
    try:
        connections_service.delete_connection(db, connection_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
