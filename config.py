
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read the Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Gemini model used by our application
MODEL_NAME = "gemini-3.5-flash-lite"

# Stop if the API key is missing
if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Check your .env file."
    )
