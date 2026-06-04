from sqlalchemy.orm import Session
from app.models.models import Cliente, Cobranca, Boleto
from app.schemas.schemas import ClienteCreate

def criar_cliente(db: Session, payload: ClienteCreate):
    cliente = db.query(Cliente).filter(Cliente.cpf_cnpj == payload.cpf_cnpj).first()
    if cliente:
        return cliente
    novo = Cliente(nome=payload.nome, cpf_cnpj=payload.cpf_cnpj, email=payload.email, telefone=payload.telefone)
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo


def listar_boletos_por_cpf(db: Session, cpf: str):
    cliente = db.query(Cliente).filter(Cliente.cpf_cnpj == cpf).first()
    if not cliente:
        return None
    boletos = []
    for cobr in cliente.cobrancas:
        for b in cobr.boletos:
            boletos.append(b)
    return boletos
