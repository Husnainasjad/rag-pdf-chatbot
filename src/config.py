import os
from dotenv import load_dotenv

# .env file load karo
load_dotenv()

# Qdrant configuration
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

# Groq configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL")


def validate_config():
    """Check kare ke required environment variables available hain ya nahi."""

    missing = []

    if not QDRANT_URL:
        missing.append("QDRANT_URL")

    if not QDRANT_API_KEY:
        missing.append("QDRANT_API_KEY")

    if not GROQ_API_KEY:
        missing.append("GROQ_API_KEY")

    if not GROQ_MODEL:
        missing.append("GROQ_MODEL")

    if missing:
        raise ValueError(
            f"Missing environment variables: {', '.join(missing)}"
        )