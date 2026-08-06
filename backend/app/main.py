from fastapi import FastAPI
from app.api.tts import router as tts_router
from app.api.health import router as health_router

app = FastAPI(
    title="AI Voice Studio API",
    version="1.0.0"
)

app.include_router(health_router)
app.include_router(tts_router)

@app.get("/")
def root():
    return {
        "message": "Welcome to AI Voice Studio 🚀",
        "status": "Running"
    }