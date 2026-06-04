from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api.routes import router as api_router
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Cora Portal Clientes - MVP")
app.include_router(api_router, prefix="/api")

# servir frontend estático
app.mount("/", StaticFiles(directory="app/static", html=True), name="static")
