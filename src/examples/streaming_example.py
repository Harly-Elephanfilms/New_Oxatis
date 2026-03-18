"""Exemple 3 : réponse streamée token par token."""
from src.agents.base_agent import BaseAgent


def main():
    agent = BaseAgent()

    prompt = "Explique en détail comment fonctionne un agent IA avec des outils."
    print(f">>> {prompt}\n")

    for token in agent.stream_chat(prompt):
        print(token, end="", flush=True)

    print("\n\n--- Streaming terminé ---")


if __name__ == "__main__":
    main()
