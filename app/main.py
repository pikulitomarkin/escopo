from fastapi import FastAPI
from dotenv import load_dotenv
import logging
from app.db.session import engine, create_db_and_tables
from app.api.routes import router as api_router

# Tenta carregar variáveis de ambiente de um arquivo .env na raiz do projeto.
try:
    load_dotenv()
except Exception as e:
    logging.getLogger("uvicorn.error").warning(f"Não foi possível carregar .env: {e}")

app = FastAPI(title="Ecossistema Educacional - Backend Fase 1")


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


app.include_router(api_router)
