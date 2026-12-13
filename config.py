"""Configuration de l'application."""

OLLAMA_URL = "http://localhost:11434"
DEFAULT_MODEL = "llama3.2"
DEFAULT_TEMPERATURE = 0.7
TIMEOUT = 120  # secondes
SYSTEM_PROMPT = (
    "Tu es un assistant intelligent, utile et concis. "
    "Tu réponds en français, de façon claire et polie."
)
