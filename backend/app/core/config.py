from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent.parent.parent

load_dotenv(BASE_DIR / ".env")

CACHE_DIR = BASE_DIR / "cache"
VOICE_DIR = BASE_DIR / "voices"
OUTPUT_DIR = BASE_DIR / "output"

CACHE_DIR.mkdir(exist_ok=True)
VOICE_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

APP_NAME = "AI Voice Studio"
VERSION = "1.0.0"

DEVICE = os.getenv("DEVICE", "cuda")