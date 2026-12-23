# SemantiQ

Trabajo Terminal 2027-A033 de ESCOM, IPN. SemantiQ busca ayudar a estudiantes, docentes y personal de la CATT a localizar fragmentos con significados similares en propuestas de protocolo en español. Las coincidencias requieren revisión humana.

**Estado actual.** Las cinco pantallas conservan los ejemplos del prototipo. La API expone una comprobación de disponibilidad. El registro de PDF, la extracción, los embeddings, el cálculo y la consulta de resultados reales quedan pendientes de implementación.

## Preparar el entorno

Usa la raíz de este repositorio, donde están `pnpm-workspace.yaml`, `backend/` y `frontend/`. Los comandos siguientes usan PowerShell en Windows. En Linux o macOS sustituye `backend\.venv\Scripts\python.exe` por `backend/.venv/bin/python`.

Necesitas Node.js 22, pnpm 10.34.3 y Python 3.11 o posterior. El entorno de referencia usa Python 3.13. Docker Compose es opcional para trabajar con la interfaz y probar la API.

```powershell
python scripts/setup.py
```

El script instala las dependencias de la interfaz con el bloqueo de pnpm, prepara `backend/.venv` e instala la API con las herramientas de prueba. Si falta `.env`, lo crea con una contraseña aleatoria para PostgreSQL. Puedes repetir el comando sin sustituir tu configuración.

## Ejecutar en desarrollo

Para la [interfaz](http://127.0.0.1:8443), ejecuta en una terminal desde la raíz del repositorio

```powershell
pnpm dev
```

Para la API, abre otra terminal en la misma raíz y ejecuta

```powershell
.\backend\.venv\Scripts\python.exe -m uvicorn app.main:app --app-dir backend --reload --reload-dir backend/app
```

La [ruta de salud](http://127.0.0.1:8000/api/v1/health) responde con `{"status":"ok"}` aunque PostgreSQL esté apagado. FastAPI publica la [documentación interactiva](http://127.0.0.1:8000/docs).

## PostgreSQL y contenedores

Para iniciar solo PostgreSQL 16 con pgvector, usa `docker compose up -d --wait db`. El primer arranque habilita la extensión `vector` en un volumen nuevo. Consulta la [guía de base de datos](database/README.md) para comprobar la extensión y gestionar las migraciones.

Para probar los tres servicios juntos, detén antes los procesos locales que ocupen los puertos 8443 y 8000. Si omitiste el script de preparación, copia `.env.example` a `.env` y asigna una contraseña propia a `POSTGRES_PASSWORD`.

```powershell
docker compose up --build
```

El contenedor de la interfaz sirve una compilación de previsualización. Para detener los servicios y conservar el volumen de PostgreSQL, ejecuta `docker compose down`.

## Organización

| Ruta | Responsabilidad |
| --- | --- |
| [frontend/src/modules](frontend/src/modules) | Cinco pantallas React y TypeScript, con componentes compartidos en `src/components/`. |
| [backend/app/modules](backend/app/modules) | Paquetes para recepción, procesamiento, representación, similitud y resultados. |
| [backend/app](backend/app) | API, configuración, acceso a datos y espacio para coordinar las etapas en `pipeline/`. |
| [backend/migrations](backend/migrations) | Configuración de Alembic para versionar las futuras tablas y vistas. |
| [database](database) | Inicialización de PostgreSQL, diagramas y datos de prueba. |
| [experiments](experiments/README.md) | Comparación entre los enfoques léxico y semántico y calibración de umbrales. |
| [docs](docs/trazabilidad.md) | Relación de pantallas, módulos, requerimientos y casos de uso del documento técnico. |
| [scripts](scripts) | Preparación reproducible del entorno local. |
| [storage](storage) | Documentos, pesos de modelos y archivos temporales de uso local. |

Usa pnpm desde la raíz para mantener un solo `pnpm-lock.yaml`. Después de trasladar el proyecto a otra máquina, instala las dependencias allí. Las carpetas `node_modules/` y `.venv/` contienen enlaces o rutas propios de cada equipo.

Git excluye los secretos, los archivos de `storage/`, los conjuntos de datos y los resultados experimentales. Evita incluir contenido privado en el código, los registros o las salidas de notebooks.

## Verificación

```powershell
pnpm typecheck
pnpm test
pnpm build
.\backend\.venv\Scripts\python.exe -m pytest -q backend/tests
```

Las pruebas de interfaz comprueban el renderizado y la navegación visible de las cinco pantallas. Las pruebas de la API verifican la ruta de salud y la configuración de la conexión. El [flujo de integración continua](.github/workflows/ci.yml) también comprueba pgvector y Alembic en una base de datos temporal.
