from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class AlertBase(BaseModel):
    device_id: int
    tipo: str
    mensagem: str
    status: Optional[str] = "aberto"
    enviado_email: Optional[bool] = False

class AlertCreate(AlertBase):
    pass

class AlertResponse(AlertBase):
    id: int
    data_hora: datetime

    class Config:
        orm_mode = True
