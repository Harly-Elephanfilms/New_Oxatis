"""Exemple 1 : conversation simple avec mémoire."""
from src.agents.base_agent import BaseAgent


def main():
    agent = BaseAgent(
        system_prompt="Tu es un expert en e-commerce spécialisé dans le secteur Oxatis."
    )

    questions = [
        "Qu'est-ce qu'une boutique en ligne performante ?",
        "Quels sont les 3 indicateurs clés à surveiller ?",
        "Comment améliorer le taux de conversion ?",
    ]

    for question in questions:
        print(f"\n>>> {question}")
        response = agent.chat(question)
        print(response)


if __name__ == "__main__":
    main()
