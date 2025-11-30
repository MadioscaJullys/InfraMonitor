from sqlalchemy import Column, Integer, Float, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime, timezone

class Metric(Base):
    __tablename__ = "metrics"

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(Integer, ForeignKey("devices.id"), nullable=False)
    tipo = Column(String(50), nullable=False)  # ex: ping, cpu, memória
    valor = Column(Float, nullable=False)
    data_hora = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    device = relationship("Device")
