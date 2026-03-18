"""Agent de base : appel simple au modèle Claude avec historique de conversation."""
import anthropic
from src.config import ANTHROPIC_API_KEY, DEFAULT_MODEL


class BaseAgent:
    """Agent conversationnel simple avec mémoire de session."""

    def __init__(self, model: str = DEFAULT_MODEL, system_prompt: str = None):
        self.client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        self.model = model
        self.system_prompt = system_prompt or "Tu es un assistant utile et précis."
        self.history: list[dict] = []

    def chat(self, message: str, max_tokens: int = 4096) -> str:
        """Envoie un message et retourne la réponse (avec mémoire de conversation)."""
        self.history.append({"role": "user", "content": message})

        response = self.client.messages.create(
            model=self.model,
            max_tokens=max_tokens,
            thinking={"type": "adaptive"},
            system=self.system_prompt,
            messages=self.history,
        )

        text = next(
            (b.text for b in response.content if b.type == "text"), ""
        )
        self.history.append({"role": "assistant", "content": text})
        return text

    def stream_chat(self, message: str, max_tokens: int = 4096):
        """Envoie un message et streame la réponse token par token."""
        self.history.append({"role": "user", "content": message})

        with self.client.messages.stream(
            model=self.model,
            max_tokens=max_tokens,
            system=self.system_prompt,
            messages=self.history,
        ) as stream:
            full_text = ""
            for text in stream.text_stream:
                full_text += text
                yield text

        self.history.append({"role": "assistant", "content": full_text})

    def reset(self):
        """Efface l'historique de conversation."""
        self.history = []
