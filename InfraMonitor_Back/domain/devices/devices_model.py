from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)
    hostname = Column(String(100), nullable=False)
    ip = Column(String(50), unique=True, nullable=False)
    tipo = Column(String(50), nullable=False)  # ex: switch, roteador, servidor
    fabricante = Column(String(50), nullable=True)
    localizacao = Column(String(100), nullable=True)
    ativo = Column(Boolean, default=True)
