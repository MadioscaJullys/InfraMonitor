from pydantic import BaseModel
from datetime import datetime

class ActionBase(BaseModel):
    user_id: int
    acao: str

class ActionCreate(ActionBase):
    pass

class ActionResponse(ActionBase):
    id: int
    data_hora: datetime
    class Config:
        orm_mode = True
