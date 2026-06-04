from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Numeric
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.base import Base

class Cliente(Base):
    __tablename__ = "clientes"
    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    cpf_cnpj = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, nullable=True)
    telefone = Column(String, nullable=True)
    criado_em = Column(DateTime, default=datetime.utcnow)

    cobrancas = relationship("Cobranca", back_populates="cliente")

class Cobranca(Base):
    __tablename__ = "cobrancas"
    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    descricao = Column(String, nullable=True)
    valor = Column(Numeric(10,2), nullable=False)
    vencimento = Column(String, nullable=True)
    status = Column(String, default="pendente")
    criado_em = Column(DateTime, default=datetime.utcnow)

    cliente = relationship("Cliente", back_populates="cobrancas")
    boletos = relationship("Boleto", back_populates="cobranca")

class Boleto(Base):
    __tablename__ = "boletos"
    id = Column(Integer, primary_key=True, index=True)
    cobranca_id = Column(Integer, ForeignKey("cobrancas.id"))
    cora_boleto_id = Column(String, nullable=True)
    linha_digitavel = Column(String, nullable=True)
    url_pdf = Column(String, nullable=True)
    status = Column(String, default="pendente")
    criado_em = Column(DateTime, default=datetime.utcnow)

    cobranca = relationship("Cobranca", back_populates="boletos")
