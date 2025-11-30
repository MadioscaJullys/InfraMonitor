from sqlalchemy.orm import Session
from domain.roles import roles_repository

def create_role(db: Session, nome: str, descricao: str | None = None):
    existing = roles_repository.get_role_by_name(db, nome)
    if existing:
        raise ValueError("Já existe um papel com este nome.")
    return roles_repository.create_role(db, nome, descricao)

def list_roles(db: Session):
    return roles_repository.get_all_roles(db)

def update_role(db: Session, id: int, nome: str, descricao: str | None = None):
    updated = roles_repository.update_role(db, id, nome, descricao)
    if not updated:
        raise ValueError("Papel não encontrado.")
    return updated

def delete_role(db: Session, id: int):
    success = roles_repository.delete_role(db, id)
    if not success:
        raise ValueError("Papel não encontrado.")
    return True
