FROM python:3.13-slim
WORKDIR /srv/backend
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
COPY pyproject.toml ./
COPY app/ ./app/
RUN python -m pip install --no-cache-dir . && useradd --create-home semantiq
COPY alembic.ini ./
COPY migrations/ ./migrations/
USER semantiq
EXPOSE 8000
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
