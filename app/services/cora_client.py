import os
import httpx

CORA_BASE = os.getenv("CORA_API_BASE_URL", "https://api.cora.com.br")
CORA_TOKEN = os.getenv("CORA_API_TOKEN", "")

def emitir_boleto_mock(cobranca):
    # mock: retorna dados fake para testar frontend/backend sem Cora real
    return {
        "cora_boleto_id": f"mock-{cobranca.id}",
        "linha_digitavel": "01234.56789 01234.567890 12345.678901 1 23456789000000",
        "url_pdf": "https://example.com/fake-boleto.pdf",
        "status": "pendente"
    }

# Exemplo de chamada real (comentado) — descomente e adapte ao docs quando tiver token
# async def emitir_boleto_real(payload):
#     headers = {"Authorization": f"Bearer {CORA_TOKEN}"}
#     async with httpx.AsyncClient() as client:
#         r = await client.post(f"{CORA_BASE}/boletos", json=payload, headers=headers, timeout=30)
#         r.raise_for_status()
#         return r.json()
