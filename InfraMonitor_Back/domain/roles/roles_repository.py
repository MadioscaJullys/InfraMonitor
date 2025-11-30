from sqlalchemy.orm import Session
from sqlalchemy import text
from domain.roles.roles_model import Role

def create_role(db: Session, nome: str, descricao: str | None = None):
    role = Role(nome=nome, descricao=descricao)
    db.add(role)
    db.commit()
    db.refresh(role)
    return role

def get_role_by_id(db: Session, id: int):
    return db.query(Role).filter(Role.id == id).first()

def get_role_by_name(db: Session, nome: str):
    return db.query(Role).filter(Role.nome == nome).first()

def get_all_roles(db: Session):
    return db.query(Role).all()

def update_role(db: Session, id: int, nome: str, descricao: str | None = None):
    role = get_role_by_id(db, id)
    if not role:
        return None
    role.nome = nome
    role.descricao = descricao
    db.commit()
    db.refresh(role)
    return role

def delete_role(db: Session, id: int):
    role = get_role_by_id(db, id)
    if not role:
        return False
    db.delete(role)
    db.commit()

    try:
        db.execute(text("SELECT setval(pg_get_serial_sequence('roles','id'), COALESCE((SELECT MAX(id) FROM roles), 0));"))
        db.commit()
    except Exception:
        db.rollback()

    return True
