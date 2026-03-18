"""Agent avec outils (tool use) — boucle agentique automatique."""
import json
import anthropic
from typing import Callable
from src.config import ANTHROPIC_API_KEY, DEFAULT_MODEL


class ToolAgent:
    """Agent capable d'utiliser des outils définis par l'utilisateur."""

    def __init__(self, model: str = DEFAULT_MODEL, system_prompt: str = None):
        self.client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        self.model = model
        self.system_prompt = system_prompt or (
            "Tu es un assistant capable d'utiliser des outils pour répondre aux questions."
        )
        self._tools: list[dict] = []
        self._handlers: dict[str, Callable] = {}

    def register_tool(
        self,
        name: str,
        description: str,
        input_schema: dict,
        handler: Callable,
    ):
        """Enregistre un outil avec sa définition JSON Schema et son handler Python."""
        self._tools.append({
            "name": name,
            "description": description,
            "input_schema": input_schema,
        })
        self._handlers[name] = handler

    def run(self, prompt: str, max_tokens: int = 4096) -> str:
        """Exécute la boucle agentique jusqu'à obtenir une réponse finale."""
        messages = [{"role": "user", "content": prompt}]

        while True:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                thinking={"type": "adaptive"},
                system=self.system_prompt,
                tools=self._tools,
                messages=messages,
            )

            if response.stop_reason == "end_turn":
                return next(
                    (b.text for b in response.content if b.type == "text"), ""
                )

            # Appel d'outils demandé par le modèle
            messages.append({"role": "assistant", "content": response.content})
            tool_results = []

            for block in response.content:
                if block.type == "tool_use":
                    handler = self._handlers.get(block.name)
                    if handler:
                        try:
                            result = handler(**block.input)
                        except Exception as e:
                            result = f"Erreur : {e}"
                            tool_results.append({
                                "type": "tool_result",
                                "tool_use_id": block.id,
                                "content": str(result),
                                "is_error": True,
                            })
                            continue
                    else:
                        result = f"Outil '{block.name}' non trouvé."

                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": str(result),
                    })

            messages.append({"role": "user", "content": tool_results})
