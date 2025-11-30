from sqlalchemy.orm import Session
from domain.actions import actions_repository
from domain.users.users_repository import get_user_by_id

def create_action(db: Session, data: dict):
    user = get_user_by_id(db, data["user_id"])
    if not user:
        raise ValueError("Usuário não encontrado.")
    return actions_repository.create_action(db, data)

def list_actions(db: Session):
    return actions_repository.get_all_actions(db)

def list_actions_by_user(db: Session, user_id: int):
    return actions_repository.get_actions_by_user(db, user_id)