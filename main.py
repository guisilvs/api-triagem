from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# CONTRATO DE API
#entrada de dados do cliente (Front-end)
class chamadoEntrada(BaseModel):
        texto: str

#resposta enviada ao cliente
class analiseSaida(BaseModel):
        categoria: str
        prioridade: str
        sentimento: str
        resumo: str

#--- rotas ---

@app.post("/api/analisar-chamado", response_model=analiseSaida)
def analisar_texto(chamado: chamadoEntrada):
    """
    Recebe um texto de suporte e retorna a análise mockada (falsa) da IA.
    """

    resposta_mockada = analiseSaida(
       categoria= "Hardware",
       prioridade= "Alta",
       sentimento= "Frustrado",
       resumo= "Colaborador relata que computador não liga" 
    )

    return resposta_mockada