![CAPA](/docs/API%20Triagem.png)
# API - Triagem Inteligente de Chamados (TI)

![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![Google Gemini](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=google&logoColor=white)

Esta é uma API RESTful desenvolvida em Python para automatizar a triagem de tickets de suporte técnico. A aplicação recebe a reclamação do usuário em texto livre e utiliza Inteligência Artificial (gemini-3.5-flash-lite) para classificar, estruturar e priorizar o atendimento de forma autônoma.



## Objetivo do Projeto

Projeto desenvolvido para consolidar conhecimentos práticos em desenvolvimento Back-end, integração de serviços de IA e boas práticas de engenharia de software (validação de dados, tratamento de exceções e testes unitários).

### 🛠️ Tecnologias Utilizadas
- **Python 3** (Linguagem Principal)
- **FastAPI** (Framework web moderno e de alta performance)
- **Pydantic** (Validação de contratos de dados / POO)
- **Google Generative AI SDK** (Integração com LLM Gemini 1.5 Flash)
- **Pytest** (Automação de testes unitários)



## Como executar o projeto localmente

### 1. Clonar o repositório
\`\`\`bash
git clone https://github.com/guisilvs/api-triagem.git
cd api-triagem
\`\`\`

### 2. Criar e ativar o ambiente virtual (Windows)
\`\`\`bash
python -m venv venv
.\venv\Scripts\activate
\`\`\`

### 3. Instalar as dependências
\`\`\`bash
pip install fastapi uvicorn google-generativeai python-dotenv pytest httpx
\`\`\`

### 4. Configurar as credenciais da IA
Crie um arquivo chamado `.env` na raiz do projeto e insira a sua chave de API do Google AI Studio:
\`\`\`env
GEMINI_API_KEY=sua_chave_secreta_aqui
\`\`\`

### 5. Iniciar o Servidor
\`\`\`bash
uvicorn main:app --reload
\`\`\`

A API estará rodando em `http://127.0.0.1:8000`. 
Acesse `http://127.0.0.1:8000/docs` para interagir com a interface interativa gerada automaticamente (Swagger UI).



## Como rodar os testes unitários
A aplicação conta com testes de validação para garantir a integridade dos dados de entrada utilizando o Pydantic.
\`\`\`bash
pytest
\`\`\`



## Rotas da API

### `POST /api/analisar-chamado`
Recebe o texto do usuário e devolve o JSON estruturado pela IA.

**💻Exemplo de Entrada (JSON):**
\`\`\`json
{
  "texto": "Meu computador não liga, a tela está preta e preciso trabalhar urgente."
}
\`\`\`

**💡Exemplo de Saída (JSON):**
\`\`\`json
{
  "categoria": "Hardware",
  "prioridade": "Alta",
  "sentimento": "Desespero/Urgência",
  "resumo": "Usuário relata que o computador não liga e apresenta tela preta."
}
\`\`\`