from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime, timezone
from database import Base

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(Integer, ForeignKey("devices.id"), nullable=False)
    tipo = Column(String(50), nullable=False)
    mensagem = Column(String(255), nullable=False)
    status = Column(String(20), default="aberto")
    data_hora = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    enviado_email = Column(Boolean, default=False)

    device = relationship("Device")
