from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from database import Base

class NetworkInterface(Base):
    __tablename__ = "network_interfaces"

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(Integer, ForeignKey("devices.id"), nullable=False)
    nome = Column(String(100), nullable=False)
    mac = Column(String(50), nullable=True)
    status = Column(String(20), default="down")  # up / down
    velocidade = Column(String(50), nullable=True)
    monitorar = Column(Boolean, default=True)

    device = relationship("Device")
