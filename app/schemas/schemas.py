from pydantic import BaseModel
from typing import Optional
from decimal import Decimal

class ClienteCreate(BaseModel):
    nome: str
    cpf_cnpj: str
    email: Optional[str] = None
    telefone: Optional[str] = None

class ClienteOut(BaseModel):
    id: int
    nome: str
    cpf_cnpj: str
    email: Optional[str]
    telefone: Optional[str]

    class Config:
        from_attributes = True

class BoletoOut(BaseModel):
    id: int
    cobranca_id: int
    cora_boleto_id: Optional[str]
    linha_digitavel: Optional[str]
    url_pdf: Optional[str]
    status: str

    class Config:
        from_attributes = True
