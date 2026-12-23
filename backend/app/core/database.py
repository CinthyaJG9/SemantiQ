"""Metadatos y conexión diferida a PostgreSQL mediante psycopg 3."""

from functools import cache

from sqlalchemy import create_engine
from sqlalchemy.engine import URL, Engine, make_url
from sqlalchemy.exc import ArgumentError
from sqlalchemy.orm import DeclarativeBase

from app.core.config import Settings


class Base(DeclarativeBase):
    """Base común de los modelos utilizados por la aplicación y Alembic."""


def get_database_url() -> URL:
    """Prioriza la URL explícita y admite las variables de Docker Compose."""
    settings = Settings()
    if settings.database_url:
        try:
            url = make_url(settings.database_url.get_secret_value())
        except (ArgumentError, ValueError):
            raise ValueError("El formato de DATABASE_URL es inválido.") from None
        if url.drivername not in {"postgresql", "postgresql+psycopg"}:
            raise ValueError("DATABASE_URL debe usar postgresql o postgresql+psycopg.")
        return url.set(drivername="postgresql+psycopg")

    if not settings.postgres_password:
        raise RuntimeError("Configura DATABASE_URL o POSTGRES_PASSWORD para usar PostgreSQL.")
    return URL.create(
        "postgresql+psycopg",
        username=settings.postgres_user,
        password=settings.postgres_password.get_secret_value(),
        host=settings.postgres_host,
        port=settings.postgres_port,
        database=settings.postgres_db,
    )


@cache
def get_engine() -> Engine:
    """Comparte un único grupo de conexiones por proceso."""
    return create_engine(get_database_url(), pool_pre_ping=True)
