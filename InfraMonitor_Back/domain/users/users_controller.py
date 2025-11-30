from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from domain.users import users_schema, users_service
from database import get_db

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/", response_model=users_schema.UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: users_schema.UserCreate, db: Session = Depends(get_db)):
    try:
        return users_service.create_user(db, user.nome, user.email, user.senha, user.role_nome)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[users_schema.UserResponse])
def list_users(db: Session = Depends(get_db)):
    return users_service.list_users(db)

@router.get("/{id}", response_model=users_schema.UserResponse)
def get_user(id: int, db: Session = Depends(get_db)):
    try:
        return users_service.get_user(db, id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.put("/{id}", response_model=users_schema.UserResponse)
def update_user(id: int, user: users_schema.UserCreate, db: Session = Depends(get_db)):
    try:
        return users_service.update_user(db, id, user.nome, user.email, user.senha, user.role_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(id: int, db: Session = Depends(get_db)):
    try:
        users_service.delete_user(db, id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
