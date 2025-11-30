from pydantic import BaseModel
from typing import Optional

class ConnectionBase(BaseModel):
    device_origem: int
    device_destino: int
    porta_origem: Optional[str] = None
    porta_destino: Optional[str] = None
    tipo: Optional[str] = None

class ConnectionCreate(ConnectionBase):
    pass

class ConnectionResponse(ConnectionBase):
    id: int
    class Config:
        orm_mode = True
