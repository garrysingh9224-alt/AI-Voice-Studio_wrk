from fastapi import APIRouter
from pydantic import BaseModel

from app.services.tts_service import TTSService

router = APIRouter(prefix="/tts", tags=["Text To Speech"])

tts = TTSService()


class TTSRequest(BaseModel):
    text: str


@router.post("/")
def generate(request: TTSRequest):

    file_path = tts.generate(request.text)

    return {
        "success": True,
        "file": file_path
    }