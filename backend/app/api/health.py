from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def health():
    return {
        "status": "ok",
        "project": "AI Voice Studio",
        "version": "1.0"
    }