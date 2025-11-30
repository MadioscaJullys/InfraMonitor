from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from domain.actions import actions_schema, actions_service
from database import get_db

router = APIRouter(prefix="/actions", tags=["Action History"])

@router.post("/", response_model=actions_schema.ActionResponse, status_code=status.HTTP_201_CREATED)
def create_action(action: actions_schema.ActionCreate, db: Session = Depends(get_db)):
    try:
        return actions_service.create_action(db, action.dict())
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[actions_schema.ActionResponse])
def list_actions(db: Session = Depends(get_db)):
    return actions_service.list_actions(db)

@router.get("/user/{user_id}", response_model=list[actions_schema.ActionResponse])
def list_actions_by_user(user_id: int, db: Session = Depends(get_db)):
    return actions_service.list_actions_by_user(db, user_id)