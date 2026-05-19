
from sqlalchemy import Column, Integer, String
from . import Base

class cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True)
    nome = Column(String(255), nullable=True)
    email = Column(String(255), unique=True, nullable=True)
    senha = Column(String(255), nullable=True)
    telefone = Column(String(20), nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "email": self.email,
            "telefone": self.telefone,
        }
