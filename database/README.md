# PostgreSQL y pgvector

El servicio `db` de Compose ejecuta [001_extensions.sql](init/001_extensions.sql) al inicializar un volumen vacío. En una instancia existente, ejecuta el archivo una vez con permisos para habilitar la extensión.

Para comprobar la versión instalada desde la raíz del repositorio, usa `docker compose exec db psql -U semantiq -d semantiq -c "SELECT extversion FROM pg_extension WHERE extname = 'vector';"`. Ajusta el usuario y la base si personalizaste sus nombres en `.env`.

- `init/` habilita la extensión. Las tablas y vistas se gestionarán con Alembic en [backend/migrations](../backend/migrations).
- `diagrams/` alojará los diagramas de la base de datos.
- `seeds/` se reserva para datos sintéticos y configuraciones validadas. No incluyas protocolos reales ni información personal.

Para añadir una tabla, declara su modelo en `backend/app/models/` e impórtalo desde el archivo `__init__.py` del paquete. Con la base local activa y desde `backend/`, genera una revisión con `python -m alembic revision --autogenerate -m "descripcion"` dentro del entorno virtual. Revisa su SQL antes de aplicar `python -m alembic upgrade head`.
