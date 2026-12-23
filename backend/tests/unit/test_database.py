import pytest

from app.core.database import get_database_url


@pytest.mark.parametrize("scheme", ["postgresql", "postgresql+psycopg"])
def test_conexion_con_psycopg3(monkeypatch, scheme):
    monkeypatch.setenv("POSTGRES_HOST", "db")
    monkeypatch.setenv("POSTGRES_PASSWORD", "ejemplo")
    monkeypatch.setenv("DATABASE_URL", f"{scheme}://localhost:5433/semantiq")
    url = get_database_url()

    assert url.drivername == "postgresql+psycopg"
    assert url.host == "localhost"
    assert url.port == 5433
    assert url.database == "semantiq"


def test_configuracion_de_compose(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "")
    monkeypatch.setenv("POSTGRES_HOST", "db")
    monkeypatch.setenv("POSTGRES_PORT", "5432")
    monkeypatch.setenv("POSTGRES_USER", "semantiq")
    monkeypatch.setenv("POSTGRES_DB", "semantiq")
    monkeypatch.setenv("POSTGRES_PASSWORD", "ejemplo@#%:/")
    url = get_database_url()

    assert url.drivername == "postgresql+psycopg"
    assert url.host == "db"
    assert url.port == 5432
    assert url.username == url.database == "semantiq"
    assert url.password == "ejemplo@#%:/"
    assert "ejemplo" not in str(url)


def test_configuracion_ausente(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "")
    monkeypatch.setenv("POSTGRES_PASSWORD", "")
    with pytest.raises(RuntimeError, match="DATABASE_URL"):
        get_database_url()


def test_rechaza_otros_motores(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite://")
    with pytest.raises(ValueError, match="DATABASE_URL"):
        get_database_url()


def test_url_invalida_no_expone_contrasena(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "postgresql://u:ejemplo@localhost:invalido/db")
    with pytest.raises(ValueError, match="DATABASE_URL") as error:
        get_database_url()
    assert "ejemplo" not in str(error.value)
