import os
import requests

def consultar_boleto_com_certificado(cpf):
    """
    Consulta boletos na API Cora usando autenticação mTLS (certificado + chave privada).
    
    Args:
        cpf (str): CPF do cliente
        
    Returns:
        dict: Detalhes do boleto ou None em caso de erro
    """
    # Caminhos dos certificados
    cert_path = os.getenv('CERT_PATH', '/caminho/para/certificate.pem')
    key_path = os.getenv('KEY_PATH', '/caminho/para/private-key.key')

    # URL do endpoint para consultar o boleto
    url = f'https://api.cora.com.br/boleto/{cpf}'  # Substitua pelo endpoint correto

    try:
        # Verificar se os certificados existem
        if not os.path.exists(cert_path):
            print(f"Erro: Certificado não encontrado em {cert_path}")
            return None
        
        if not os.path.exists(key_path):
            print(f"Erro: Chave privada não encontrada em {key_path}")
            return None
        
        # Fazer a requisição usando os certificados
        print(f"Consultando {url} com certificados...")
        response = requests.get(url, cert=(cert_path, key_path), timeout=30)

        # Verificar se a requisição teve sucesso
        if response.status_code == 200:
            print("✓ Requisição bem-sucedida")
            return response.json()
        else:
            print(f"✗ Erro ao consultar boleto: {response.status_code}")
            print(f"Resposta: {response.text}")
            return None
    except requests.exceptions.SSLError as e:
        print(f"Erro SSL: {e}")
        return None
    except requests.exceptions.ConnectionError as e:
        print(f"Erro de conexão: {e}")
        return None
    except Exception as e:
        print(f"Ocorreu um erro: {e}")
        return None

if __name__ == "__main__":
    import sys
    
    # Obter CPF da linha de comando ou usar padrão
    cpf_cliente = sys.argv[1] if len(sys.argv) > 1 else "12345678900"
    
    print(f"Testando autenticação com certificados para CPF: {cpf_cliente}")
    print(f"CERT_PATH: {os.getenv('CERT_PATH', 'não configurada')}")
    print(f"KEY_PATH: {os.getenv('KEY_PATH', 'não configurada')}")
    print("-" * 50)
    
    boleto = consultar_boleto_com_certificado(cpf_cliente)
    
    if boleto:
        print("\nDetalhes do boleto:")
        print(boleto)
    else:
        print("\n✗ Não foi possível obter os detalhes do boleto.")
