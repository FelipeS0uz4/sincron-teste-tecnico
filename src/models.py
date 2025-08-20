from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Paciente(Base):
    __tablename__ = "pacientes"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    condicao = Column(String(100))
    prioridade = Column(String(20), default="NORMAL")
    leito_id = Column(Integer, ForeignKey("leitos.id"), nullable=True)

class Leito(Base):
    __tablename__ = "leitos"

    id = Column(Integer, primary_key=True, index=True)
    numero = Column(String(20), unique=True, nullable=False)
    status = Column(String(20), default="LIVRE") 
    paciente = relationship("Paciente", backref="leito")