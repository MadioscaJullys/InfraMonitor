from pydantic import BaseModel
from datetime import datetime

class MetricBase(BaseModel):
    device_id: int
    tipo: str
    valor: float

class MetricCreate(MetricBase):
    pass

class MetricResponse(MetricBase):
    id: int
    data_hora: datetime

    class Config:
        orm_mode = True
