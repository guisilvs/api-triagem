from fastapi import FastAPI

#criar a aplicação FastAPI
app = FastAPI()

@app.get("/")
def raiz_da_api():
    return{"mensagem": "Olá, Mundo! Minha primeira API FastAPI está no ar hehe"}