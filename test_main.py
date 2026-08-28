from fastapi.testclient import TestClient
from main import app

#cria um teste de cliente para a API app (from main)
client = TestClient(app)

def teste_rejeitar_texto_curto():
    """Testar se o pydantic está bloqueando textos menores de 5 caracteres"""

    #prepara o JSON inválido
    payload_invalido = {"texto": "oba"}

    #faz a requisição post para o servidor com o JSON criado
    resposta = client.post("/api/analisar-chamado", json=payload_invalido)

    #verifica se o erro retornado é 422
    assert resposta.status_code == 422

    #verifica a mensagem de erro retornada
    log_error = resposta.json()
    assert "detail" in log_error
