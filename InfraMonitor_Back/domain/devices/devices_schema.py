from pydantic import BaseModel, IPvAnyAddress
from typing import Optional

class DeviceBase(BaseModel):
    hostname: str
    ip: IPvAnyAddress
    tipo: str
    fabricante: Optional[str] = None
    localizacao: Optional[str] = None
    ativo: Optional[bool] = True

class DeviceCreate(DeviceBase):
    pass

# Para updates parciais: todos os campos são opcionais aqui.
class DeviceUpdate(BaseModel):
    hostname: Optional[str] = None
    ip: Optional[IPvAnyAddress] = None
    tipo: Optional[str] = None
    fabricante: Optional[str] = None
    localizacao: Optional[str] = None
    ativo: Optional[bool] = None

class DeviceResponse(DeviceBase):
    id: int

    class Config:
        orm_mode = True
