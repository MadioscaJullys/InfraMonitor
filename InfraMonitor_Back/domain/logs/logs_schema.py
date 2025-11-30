from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class LogBase(BaseModel):
    evento: str
    tipo: str
    device_id: Optional[int] = None
    user_id: Optional[int] = None

class LogCreate(LogBase):
    pass

class LogResponse(LogBase):
    id: int
    data_hora: datetime

    class Config:
        orm_mode = True
