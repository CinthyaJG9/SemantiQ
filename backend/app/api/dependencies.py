"""Dependencias compartidas por las rutas que requieren persistencia."""

from collections.abc import Iterator

from sqlalchemy.orm import Session

from app.core.database import get_engine


def get_session() -> Iterator[Session]:
    """Entrega una sesión por solicitud. Cada operación decide cuándo confirmar."""
    with Session(get_engine()) as session:
        yield session
