from fastapi import APIRouter, HTTPException, Depends, Request
from typing import List
from app.schemas.schemas import ClienteCreate, ClienteOut, BoletoOut
from app.db.session import get_db
from app.models.models import Cliente, Cobranca, Boleto
from app.services.boletos_service import listar_boletos_por_cpf, criar_cliente
from app.services.cora_client import consultar_boleto_com_certificado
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

@router.get("/boletos/cora/{cpf}")
async def api_consultar_boletos_cora(cpf: str):
    """
    Consulta boletos diretamente na API Cora usando autenticação mTLS (certificado + chave privada).
    
    Args:
        cpf (str): CPF do cliente
        
    Returns:
        dict: Detalhes do boleto da API Cora
        
    Raises:
        HTTPException: 404 se o boleto não for encontrado, 503 se houver erro na conexão
    """
    boleto = consultar_boleto_com_certificado(cpf)
    
    if boleto is None:
        raise HTTPException(status_code=503, detail="Erro ao consultar API Cora. Verifique os certificados.")
    
    if not boleto:
        raise HTTPException(status_code=404, detail="Boleto não encontrado na API Cora")
    
    return boleto

# webhook simples (recebe POST da Cora)
@router.post("/webhook/cora")
async def webhook_cora(request: Request):
    payload = await request.json()
    # Para MVP: só logar (implementação de validação HMAC fica no service futuramente)
    return {"received": True, "payload_preview": payload}
