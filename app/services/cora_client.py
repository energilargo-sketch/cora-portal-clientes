import os
import httpx
import requests

# Configurações da API Cora
CORA_BASE = os.getenv("CORA_API_BASE_URL", "https://api.cora.com.br")
CORA_TOKEN = os.getenv("CORA_API_TOKEN", "")

# Certificados para autenticação mTLS
CERT_PATH = os.getenv("CERT_PATH", "/Users/geovannialvesdossantosjunior/Desktop/certificate.pem")
KEY_PATH = os.getenv("KEY_PATH", "/Users/geovannialvesdossantosjunior/Desktop/private-key.key")

def emitir_boleto_mock(cobranca):
    # mock: retorna dados fake para testar frontend/backend sem Cora real
    return {
        "cora_boleto_id": f"mock-{cobranca.id}",
        "linha_digitavel": "01234.56789 01234.567890 12345.678901 1 23456789000000",
        "url_pdf": "https://example.com/fake-boleto.pdf",
        "status": "pendente"
    }

def consultar_boleto_com_certificado(cpf):
    """
    Consulta boletos na API Cora usando autenticação mTLS (certificado + chave privada).
    
    Args:
        cpf (str): CPF do cliente
        
    Returns:
        dict: Detalhes do boleto ou None em caso de erro
    """
    url = f"{CORA_BASE}/boleto/{cpf}"
    
    try:
        # Verificar se os certificados existem
        if not os.path.exists(CERT_PATH) or not os.path.exists(KEY_PATH):
            print(f"Certificados não encontrados: CERT_PATH={CERT_PATH}, KEY_PATH={KEY_PATH}")
            return None
        
        # Fazer a requisição usando os certificados
        response = requests.get(url, cert=(CERT_PATH, KEY_PATH), timeout=30)
        
        # Verificar se a requisição teve sucesso
        if response.status_code == 200:
            return response.json()
        else:
            print(f"Erro ao consultar boleto: {response.status_code} - {response.text}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"Erro na requisição: {e}")
        return None
    except Exception as e:
        print(f"Ocorreu um erro: {e}")
        return None

# Exemplo de chamada real (comentado) — descomente e adapte ao docs quando tiver token
# async def emitir_boleto_real(payload):
#     headers = {"Authorization": f"Bearer {CORA_TOKEN}"}
#     async with httpx.AsyncClient() as client:
#         r = await client.post(f"{CORA_BASE}/boletos", json=payload, headers=headers, timeout=30)
#         r.raise_for_status()
#         return r.json()
