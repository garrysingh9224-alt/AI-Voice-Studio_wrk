from typing import Optional

from fastapi import APIRouter
from pydantic import BaseModel

from app.services.tts_service import TTSService

router = APIRouter(
    prefix="/tts",
    tags=["Text To Speech"],
)

tts = TTSService()


class TTSRequest(BaseModel):
    text: str
    engine: Optional[str] = "chatterbox"


@router.post("/")
def generate(request: TTSRequest):

    output = tts.generate(
        text=request.text,
        engine=request.engine,
    )

    return {
        "success": True,
        "engine": request.engine,
        "file": output,
    }


@router.get("/engines")
def engines():

    return {
        "available_engines": tts.available_engines()
    }