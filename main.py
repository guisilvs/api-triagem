import os #comunica com o sistema
import json
import google.generativeai as genai
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# --- PREPARAR CONEXÃO REMOTA COM LLM ---
#carregar .env (chave-api)
load_dotenv()

CHAVE_API = os.getenv("GEMINI_API_KEY")
if not CHAVE_API:
       raise ValueError("Chave de API não identificada no arquivo .env")

genai.configure(api_key=CHAVE_API)

#escolhe, prepara o modelo e configura a variável
modelo_ai = genai.GenerativeModel("gemini-3.5-flash-lite")

#System Prompt
SYSTEM_PROMPT = """
    Você é um assistente de triagem de chamados de TI.
    Analise o texto do usuário e devolva EXATAMENTE um JSON com as chaves:
    'categoria', 'prioridade', 'sentimento' e 'resumo'.
    Não escreva mais nada além do JSON puro.
    """


app = FastAPI()

# CONTRATO DE API
#entrada de dados do cliente (Front-end)
class chamadoEntrada(BaseModel):
        texto: str = Field(..., min_length=5, description="Tamanho de texto inválido")

#resposta enviada ao cliente
class analiseSaida(BaseModel):
        categoria: str
        prioridade: str
        sentimento: str
        resumo: str

#--- ROTAS ---

@app.post("/api/analisar-chamado", response_model=analiseSaida)
def analisar_texto(chamado: chamadoEntrada):

    #definição do prompt final para a IA
    texto_final = f"{SYSTEM_PROMPT}\n\n Texto do usuário{chamado.texto}"

    try:
           #processamento do texto pela IA
           resposta_ai = modelo_ai.generate_content(texto_final)
           texto_resposta = resposta_ai.text

           print(texto_resposta)
           
           #tratamento de texto: remove possiveis caracteres adicionais vindas da IA
           texto_resposta = texto_resposta.replace("```json", "").replace("```", "").strip()

           #cria um dicionario com o texto da IA
           dados_dicionario = json.loads(texto_resposta)

           resposta_final = analiseSaida(
                  categoria= dados_dicionario.get("categoria", "Não identificada"),
                  prioridade= dados_dicionario.get("prioridade", "Normal"),
                  sentimento= dados_dicionario.get("sentimento", "Neutro"),
                  resumo= dados_dicionario.get("resumo", "Sem resumo")
           )

           return resposta_final

    except json.JSONDecodeError:
          raise HTTPException(
                status_code=500,
                detail="Ocorreu um problema de formatação com a resposta da IA"     
          )
    
    except Exception as e:
            raise HTTPException(status_code=500, detail=f"Erro ao processar a IA: {str(e)}")
