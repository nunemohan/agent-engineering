
import os
from pathlib import Path
from dotenv import load_dotenv

# Identify project root
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Load environment variables
load_dotenv(PROJECT_ROOT / ".env")

# Read API configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

MODEL_NAME = os.getenv(
    "OPENAI_MODEL",
    "gpt-4o-mini"
)

# Validate API key
if not OPENAI_API_KEY:
    raise ValueError(
        "OPENAI_API_KEY is missing. Check your .env file."
    )