from sqlalchemy.orm import Session
from sqlalchemy import text
from domain.actions.actions_model import ActionHistory

def create_action(db: Session, data: dict):
    action = ActionHistory(**data)
    db.add(action)
    db.commit()
    db.refresh(action)
    return action

def get_all_actions(db: Session):
    return db.query(ActionHistory).order_by(ActionHistory.data_hora.desc()).all()

def get_actions_by_user(db: Session, user_id: int):
    return db.query(ActionHistory).filter(ActionHistory.user_id == user_id).order_by(ActionHistory.data_hora.desc()).all()


def delete_action(db: Session, id: int):
    action = db.query(ActionHistory).filter(ActionHistory.id == id).first()
    if not action:
        return False
    db.delete(action)
    db.commit()

    try:
        db.execute(text("SELECT setval(pg_get_serial_sequence('actions_history','id'), COALESCE((SELECT MAX(id) FROM actions_history), 0));"))
        db.commit()
    except Exception:
        db.rollback()

    return True
