from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from database import Base

class EventLog(Base):
    __tablename__ = "event_logs"

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(Integer, ForeignKey("devices.id"), nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    evento = Column(String(255), nullable=False)
    tipo = Column(String(50), nullable=False)  # erro, info, aviso
    data_hora = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    device = relationship("Device")
