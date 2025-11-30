from sqlalchemy.orm import Session
from sqlalchemy import text
from domain.users.users_model import User
from core.security import hash_password

def create_user(db: Session, nome: str, email: str, senha: str, role_id: int | None):
    user = User(nome=nome, email=email, senha=hash_password(senha), role_id=role_id)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user_by_id(db: Session, id: int):
    return db.query(User).filter(User.id == id).first()

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def get_all_users(db: Session):
    return db.query(User).all()

def update_user(db: Session, id: int, nome: str, email: str, senha: str | None, role_id: int | None):
    user = get_user_by_id(db, id)
    if not user:
        return None
    user.nome = nome
    user.email = email
    if senha:
        user.senha = hash_password(senha)
    user.role_id = role_id
    db.commit()
    db.refresh(user)
    return user

def delete_user(db: Session, id: int):
    user = get_user_by_id(db, id)
    if not user:
        return False
    db.delete(user)
    db.commit()

    # Reset sequence for Postgres to avoid gaps on next insert
    try:
        db.execute(text("SELECT setval(pg_get_serial_sequence('users','id'), COALESCE((SELECT MAX(id) FROM users), 0));"))
        db.commit()
    except Exception:
        db.rollback()

    return True
