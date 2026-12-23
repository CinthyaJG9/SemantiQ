from fastapi import APIRouter

router = APIRouter()


@router.get("/health", tags=["Sistema"], summary="Comprobar que la API responde")
def health() -> dict[str, str]:
    """Comprueba el proceso de la API sin abrir conexiones externas."""
    return {"status": "ok"}
