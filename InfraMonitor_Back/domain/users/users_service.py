from sqlalchemy.orm import Session
from domain.users import users_repository
from domain.roles import roles_repository

def create_user(db: Session, nome: str, email: str, senha: str, role_nome: str | None):
    if users_repository.get_user_by_email(db, email):
        raise ValueError("E-mail já cadastrado.")
    
    # Buscar o role pelo nome e obter o ID
    role_id = None
    if role_nome:
        role = roles_repository.get_role_by_name(db, role_nome)
        if not role:
            raise ValueError(f"Role '{role_nome}' não encontrado.")
        role_id = role.id
    
    return users_repository.create_user(db, nome, email, senha, role_id)

def list_users(db: Session):
    return users_repository.get_all_users(db)

def get_user(db: Session, id: int):
    user = users_repository.get_user_by_id(db, id)
    if not user:
        raise ValueError("Usuário não encontrado.")
    return user

def update_user(db: Session, id: int, nome: str, email: str, senha: str | None, role_id: int | None):
    updated = users_repository.update_user(db, id, nome, email, senha, role_id)
    if not updated:
        raise ValueError("Usuário não encontrado.")
    return updated

def delete_user(db: Session, id: int):
    success = users_repository.delete_user(db, id)
    if not success:
        raise ValueError("Usuário não encontrado.")
    return True
