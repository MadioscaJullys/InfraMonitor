from pydantic import BaseModel
from typing import Optional

class InterfaceBase(BaseModel):
    device_id: int
    nome: str
    mac: Optional[str] = None
    status: Optional[str] = "down"
    velocidade: Optional[str] = None
    monitorar: Optional[bool] = True

class InterfaceCreate(InterfaceBase):
    pass

class InterfaceResponse(InterfaceBase):
    id: int
    class Config:
        orm_mode = True
