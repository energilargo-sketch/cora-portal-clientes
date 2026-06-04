from fastapi import APIRouter, HTTPException, Depends, Request
from typing import List
from app.schemas.schemas import ClienteCreate, ClienteOut, BoletoOut
from app.db.session import get_db
from app.models.models import Cliente, Cobranca, Boleto
from app.services.boletos_service import listar_boletos_por_cpf, criar_cliente
from sqlalchemy.orm import Session

router = APIRouter()

@router.get("/health")
async def health():
    return {"status": "ok"}

@router.post("/clientes", response_model=ClienteOut)
def api_criar_cliente(payload: ClienteCreate, db: Session = Depends(get_db)):
    cliente = criar_cliente(db, payload)
    return cliente

@router.get("/consultar-boletos", response_model=List[BoletoOut])
def api_consultar_boletos(cpf: str, db: Session = Depends(get_db)):
    boletos = listar_boletos_por_cpf(db, cpf)
    if boletos is None:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return boletos

@router.get("/boletos", response_model=List[BoletoOut])
def api_consultar_boletos_alias(cpf: str, db: Session = Depends(get_db)):
    boletos = listar_boletos_por_cpf(db, cpf)
    if boletos is None:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return boletos

# webhook simples (recebe POST da Cora)
@router.post("/webhook/cora")
async def webhook_cora(request: Request):
    payload = await request.json()
    # Para MVP: só logar (implementação de validação HMAC fica no service futuramente)
    return {"received": True, "payload_preview": payload}
