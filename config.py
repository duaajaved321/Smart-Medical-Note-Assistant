"""Configuration and Groq client initialization."""

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

BASE_URL = "https://api.groq.com/openai/v1"
DEFAULT_MODEL = "openai/gpt-oss-20b"


def get_api_config() -> str:
    """Return the configured Groq API key or raise a clear error."""
    api_key = os.getenv("GROQ_API_KEY", "").strip()
    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing. Add it to Streamlit Secrets or a local .env file."
        )
    return api_key


def get_model() -> str:
    """Read the Groq model name from the environment."""
    return os.getenv("GROQ_MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL


def create_llm_client() -> OpenAI:
    """Create an OpenAI-compatible client for the Groq API."""
    return OpenAI(
        api_key=get_api_config(),
        base_url=BASE_URL,
        timeout=60.0,
        max_retries=0,
    )


MODEL = get_model()
