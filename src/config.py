"""Configuration centrale — charge les variables d'environnement."""
import os
from dotenv import load_dotenv

load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
if not ANTHROPIC_API_KEY:
    raise EnvironmentError(
        "ANTHROPIC_API_KEY manquant. Copier .env.example en .env et renseigner la clé."
    )

# Modèles disponibles
MODEL_OPUS = "claude-opus-4-6"
MODEL_SONNET = "claude-sonnet-4-6"
MODEL_HAIKU = "claude-haiku-4-5"

# Modèle par défaut
DEFAULT_MODEL = MODEL_OPUS
