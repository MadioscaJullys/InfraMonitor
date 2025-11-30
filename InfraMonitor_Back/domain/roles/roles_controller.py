from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from domain.roles import roles_schema, roles_service
from database import get_db

router = APIRouter(prefix="/roles", tags=["Roles"])

@router.post("/", response_model=roles_schema.RoleResponse, status_code=status.HTTP_201_CREATED)
def create_role(role: roles_schema.RoleCreate, db: Session = Depends(get_db)):
    try:
        return roles_service.create_role(db, role.nome, role.descricao)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[roles_schema.RoleResponse])
def list_roles(db: Session = Depends(get_db)):
    return roles_service.list_roles(db)

@router.get("/{id}", response_model=roles_schema.RoleResponse)
def get_role(id: int, db: Session = Depends(get_db)):
    try:
        return roles_service.get_role(db, id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/{id}", response_model=roles_schema.RoleResponse)
def update_role(id: int, role: roles_schema.RoleUpdate, db: Session = Depends(get_db)):
    try:
        return roles_service.update_role(db, id, role.nome, role.descricao)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_role(id: int, db: Session = Depends(get_db)):
    try:
        roles_service.delete_role(db, id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
