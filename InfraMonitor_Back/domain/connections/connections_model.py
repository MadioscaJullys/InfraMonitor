from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Connection(Base):
    __tablename__ = "connections"

    id = Column(Integer, primary_key=True, index=True)
    device_origem = Column(Integer, ForeignKey("devices.id"), nullable=False)
    device_destino = Column(Integer, ForeignKey("devices.id"), nullable=False)
    porta_origem = Column(String(50), nullable=True)
    porta_destino = Column(String(50), nullable=True)
    tipo = Column(String(50), nullable=True)  # Ex: ethernet, fibra, vpn

    origem = relationship("Device", foreign_keys=[device_origem])
    destino = relationship("Device", foreign_keys=[device_destino])
