"""Alembic usa la misma configuración y los mismos metadatos que la API."""

from alembic import context

from app import models  # Carga las entidades registradas en app.models.
from app.core.database import Base, get_database_url, get_engine


def run_migrations() -> None:
    if context.is_offline_mode():
        context.configure(
            url=get_database_url(),
            target_metadata=Base.metadata,
            literal_binds=True,
        )
        with context.begin_transaction():
            context.run_migrations()
        return

    with get_engine().connect() as connection:
        context.configure(connection=connection, target_metadata=Base.metadata)
        with context.begin_transaction():
            context.run_migrations()


run_migrations()
