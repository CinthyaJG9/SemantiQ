"""Punto de entrada de la aplicación ASGI."""

from fastapi import FastAPI

from app.api.router import router

app = FastAPI(title="SemantiQ")
app.include_router(router, prefix="/api/v1")
