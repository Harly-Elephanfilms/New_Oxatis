"""Exemple 2 : agent avec outils (calcul, date, recherche)."""
from src.agents.tool_agent import ToolAgent
from src.tools.custom_tools import TOOLS, HANDLERS


def main():
    agent = ToolAgent(
        system_prompt=(
            "Tu es un assistant commercial pour Oxatis. "
            "Utilise les outils disponibles pour répondre avec précision."
        )
    )

    # Enregistrer tous les outils
    for tool_def in TOOLS:
        agent.register_tool(
            name=tool_def["name"],
            description=tool_def["description"],
            input_schema=tool_def["input_schema"],
            handler=HANDLERS[tool_def["name"]],
        )

    prompts = [
        "Quelle est la date d'aujourd'hui ?",
        "Calcule le chiffre d'affaires si je vends 150 articles à 29.99€ avec 20% de TVA.",
        "Qu'est-ce qu'un agent IA ?",
    ]

    for prompt in prompts:
        print(f"\n>>> {prompt}")
        result = agent.run(prompt)
        print(result)


if __name__ == "__main__":
    main()
