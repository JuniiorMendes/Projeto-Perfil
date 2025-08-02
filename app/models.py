from sqlalchemy import Column, Integer, String
from .database import Base

class Perfil(Base):
    __tablename__ = "perfis"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    cpf = Column(String, unique=True, nullable=False)
    endereco = Column(String, nullable=False)
    imagem = Column(String, nullable=False)
