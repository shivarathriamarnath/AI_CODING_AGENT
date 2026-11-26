import os
from pathlib import Path

from dotenv import load_dotenv

# Load .env from the project root (AI_CODING_AGENT/), no matter where uvicorn is started from
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# --- Groq (used by app/services/llm.py) ---
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "llama-3.3-70b-versatile")

# --- Google (optional, only if you still use Gemini somewhere) ---
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GROQ_API_KEY:
    raise ValueError(
        f"GROQ_API_KEY is missing. Add it to {BASE_DIR / '.env'}"
    )
