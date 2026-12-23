"""Prepara el entorno local desde cualquier directorio, sin iniciar servicios."""

import os
from pathlib import Path
import secrets
import shutil
import subprocess
import sys
import venv


ROOT = Path(__file__).resolve().parents[1]
BACKEND = ROOT / "backend"
VENV = BACKEND / ".venv"


def main() -> None:
    if sys.version_info < (3, 11):
        raise SystemExit("SemantiQ requiere Python 3.11 o posterior.")
    pnpm = shutil.which("pnpm")
    if not pnpm:
        raise SystemExit("Instala pnpm 10.34.3 para preparar el frontend.")
    subprocess.run([pnpm, "install", "--frozen-lockfile"], cwd=ROOT, check=True)

    python = VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    if not python.is_file():
        venv.create(VENV, with_pip=True)
    subprocess.run(
        [str(python), "-m", "pip", "install", "-e", ".[dev]"], cwd=BACKEND, check=True
    )

    env = ROOT / ".env"
    if not env.exists():
        template = (ROOT / ".env.example").read_text(encoding="utf-8")
        password = secrets.token_hex(24)
        with env.open("x", encoding="utf-8") as config:
            config.write(template.replace("POSTGRES_PASSWORD=", f"POSTGRES_PASSWORD={password}", 1))
        print("Se creó .env con una contraseña local de PostgreSQL.")
    print("Entorno de SemantiQ listo.")


if __name__ == "__main__":
    main()
