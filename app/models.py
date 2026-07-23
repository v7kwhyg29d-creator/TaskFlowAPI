from sqlalchemy import Column, Integer, String, Text

from app.database import Base


class Chamado(Base):
    __tablename__ = "chamados"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(100), nullable=False)
    descricao = Column(Text, nullable=False)
    prioridade = Column(String(20), default="media")
    status = Column(String(20), default="aberto")