#resoponsavel por inniciar a aplicação, configurar rotas e integrar os componentes do backend
# main.py

from fastapi import FastAPI
from backend.routes.chat import router

app = FastAPI(title="FinAI")

app.include_router(router)