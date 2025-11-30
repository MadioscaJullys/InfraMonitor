from typing import Optional
from core.schemas import BaseSchema

class RoleBase(BaseSchema):
    nome: str
    descricao: Optional[str] = None

class RoleCreate(RoleBase):
    pass

class RoleUpdate(RoleBase):
    pass

class RoleResponse(RoleBase):
    id: int

    # Pydantic v2: use `model_config` instead of class-based Config
    model_config = {"from_attributes": True, "populate_by_name": True}
