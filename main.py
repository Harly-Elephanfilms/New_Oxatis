"""Point d'entrée principal — démo interactive."""
from src.agents.tool_agent import ToolAgent
from src.tools.custom_tools import TOOLS, HANDLERS


def main():
    print("=== New_Oxatis Agent IA ===\n")

    agent = ToolAgent(
        system_prompt=(
            "Tu es un assistant intelligent pour la plateforme Oxatis. "
            "Tu aides les marchands à développer leur e-commerce. "
            "Utilise les outils disponibles quand c'est utile."
        )
    )

    for tool_def in TOOLS:
        agent.register_tool(
            name=tool_def["name"],
            description=tool_def["description"],
            input_schema=tool_def["input_schema"],
            handler=HANDLERS[tool_def["name"]],
        )

    print("Agent prêt. Tapez 'quitter' pour arrêter.\n")

    while True:
        user_input = input("Vous : ").strip()
        if not user_input or user_input.lower() in ("quitter", "exit", "quit"):
            print("Au revoir !")
            break

        response = agent.run(user_input)
        print(f"\nAgent : {response}\n")


if __name__ == "__main__":
    main()
