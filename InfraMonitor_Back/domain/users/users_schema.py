from core.schemas import BaseSchema
from pydantic import EmailStr
from typing import Optional


class UserBase(BaseSchema):
    nome: str
    email: EmailStr


class UserCreate(UserBase):
    senha: str
    role_nome: Optional[str] = None


class UserResponse(UserBase):
    id: int
    role_id: Optional[int]
