"""Exemple 4 : orchestration multi-agents."""
from src.agents.multi_agent import MultiAgent


def main():
    orchestrator = MultiAgent()

    # Définir des sous-agents spécialisés
    orchestrator.add_agent(
        name="analyste",
        role="Tu es un analyste e-commerce. Tu analyses des données de vente et identifies des tendances.",
    )
    orchestrator.add_agent(
        name="redacteur",
        role="Tu es un rédacteur web. Tu crées des descriptions de produits convaincantes et optimisées SEO.",
    )
    orchestrator.add_agent(
        name="support",
        role="Tu es un agent support client. Tu réponds aux questions clients avec empathie et précision.",
    )

    objective = (
        "Préparer le lancement d'une nouvelle gamme de produits high-tech sur la boutique Oxatis."
    )

    print(f"Objectif : {objective}\n")
    print("Orchestration en cours...\n")

    results = orchestrator.orchestrate(objective)

    for agent_name, result in results.items():
        print(f"[{agent_name.upper()}]")
        print(result)
        print("-" * 60)


if __name__ == "__main__":
    main()
