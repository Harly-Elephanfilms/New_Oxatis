"""Multi-agent : orchestrateur + sous-agents spécialisés."""
import anthropic
from typing import Callable
from src.config import ANTHROPIC_API_KEY, DEFAULT_MODEL, MODEL_HAIKU


class SubAgent:
    """Sous-agent spécialisé dans une tâche précise."""

    def __init__(self, name: str, role: str, model: str = MODEL_HAIKU):
        self.name = name
        self.role = role
        self.client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        self.model = model

    def execute(self, task: str, max_tokens: int = 2048) -> str:
        response = self.client.messages.create(
            model=self.model,
            max_tokens=max_tokens,
            system=self.role,
            messages=[{"role": "user", "content": task}],
        )
        return next((b.text for b in response.content if b.type == "text"), "")


class MultiAgent:
    """
    Orchestrateur qui délègue des tâches à des sous-agents spécialisés.
    L'orchestrateur utilise Opus pour la planification, les sous-agents
    utilisent des modèles plus légers pour l'exécution.
    """

    def __init__(self, model: str = DEFAULT_MODEL):
        self.client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        self.model = model
        self.sub_agents: dict[str, SubAgent] = {}

    def add_agent(self, name: str, role: str, model: str = MODEL_HAIKU):
        """Ajoute un sous-agent spécialisé."""
        self.sub_agents[name] = SubAgent(name=name, role=role, model=model)

    def delegate(self, agent_name: str, task: str) -> str:
        """Délègue une tâche à un sous-agent."""
        agent = self.sub_agents.get(agent_name)
        if not agent:
            return f"Agent '{agent_name}' non trouvé."
        return agent.execute(task)

    def orchestrate(self, objective: str) -> dict[str, str]:
        """
        L'orchestrateur décompose l'objectif, délègue aux sous-agents
        et retourne un rapport consolidé.
        """
        agents_desc = "\n".join(
            f"- {name}: {agent.role}"
            for name, agent in self.sub_agents.items()
        )

        plan_prompt = f"""
Tu es un orchestrateur. Voici l'objectif : {objective}

Agents disponibles :
{agents_desc}

Décompose l'objectif en tâches et assigne chaque tâche à l'agent le plus adapté.
Réponds en JSON avec ce format :
[{{"agent": "nom_agent", "task": "description de la tâche"}}]
Uniquement le JSON, sans texte autour.
"""

        response = self.client.messages.create(
            model=self.model,
            max_tokens=1024,
            messages=[{"role": "user", "content": plan_prompt}],
        )

        import json
        plan_text = next(
            (b.text for b in response.content if b.type == "text"), "[]"
        )

        try:
            # Nettoyer le JSON si entouré de backticks
            plan_text = plan_text.strip().strip("```json").strip("```").strip()
            plan = json.loads(plan_text)
        except json.JSONDecodeError:
            return {"error": f"Plan invalide: {plan_text}"}

        results = {}
        for step in plan:
            agent_name = step.get("agent")
            task = step.get("task")
            if agent_name and task:
                results[agent_name] = self.delegate(agent_name, task)

        return results
