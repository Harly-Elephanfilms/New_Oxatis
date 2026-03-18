"""
Outils prêts à l'emploi pour les agents.
Chaque outil a une définition JSON Schema + un handler Python.
"""
import datetime
import json
import math


# ── Handlers ──────────────────────────────────────────────────────────────────

def get_current_datetime() -> str:
    """Retourne la date et l'heure actuelles."""
    now = datetime.datetime.now()
    return now.strftime("%A %d %B %Y, %H:%M:%S")


def calculate(expression: str) -> str:
    """
    Évalue une expression mathématique simple.
    Sécurisé : utilise uniquement les fonctions math standard.
    """
    allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("_")}
    allowed_names["abs"] = abs
    allowed_names["round"] = round
    try:
        result = eval(expression, {"__builtins__": {}}, allowed_names)  # noqa: S307
        return str(result)
    except Exception as e:
        return f"Erreur de calcul : {e}"


def search_knowledge_base(query: str, topic: str = "général") -> str:
    """
    Simule une recherche dans une base de connaissances.
    À remplacer par une vraie intégration (Supabase, Pinecone, etc.)
    """
    # Données fictives — remplacer par une vraie BDD
    knowledge = {
        "python": "Python est un langage de programmation interprété, orienté objet.",
        "claude": "Claude est un assistant IA développé par Anthropic.",
        "agent": "Un agent IA est un système autonome qui perçoit son environnement et agit pour atteindre des objectifs.",
    }
    query_lower = query.lower()
    for key, value in knowledge.items():
        if key in query_lower:
            return value
    return f"Aucun résultat trouvé pour '{query}' dans le topic '{topic}'."


def format_output(data: str, format_type: str = "markdown") -> str:
    """Formate une chaîne de texte selon le format demandé."""
    if format_type == "uppercase":
        return data.upper()
    if format_type == "json":
        try:
            parsed = json.loads(data)
            return json.dumps(parsed, indent=2, ensure_ascii=False)
        except json.JSONDecodeError:
            return f'{{"text": "{data}"}}'
    # markdown par défaut
    return f"**Résultat :** {data}"


# ── Définitions JSON Schema (pour l'API Claude) ──────────────────────────────

TOOLS = [
    {
        "name": "get_current_datetime",
        "description": "Retourne la date et l'heure actuelles.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": [],
        },
    },
    {
        "name": "calculate",
        "description": (
            "Évalue une expression mathématique. "
            "Exemples : '2 + 2', 'sqrt(16)', 'pi * 5**2'."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Expression mathématique à évaluer.",
                }
            },
            "required": ["expression"],
        },
    },
    {
        "name": "search_knowledge_base",
        "description": "Recherche des informations dans la base de connaissances.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Terme ou question à rechercher.",
                },
                "topic": {
                    "type": "string",
                    "description": "Domaine de recherche (optionnel).",
                },
            },
            "required": ["query"],
        },
    },
    {
        "name": "format_output",
        "description": "Formate un texte en markdown, uppercase ou JSON.",
        "input_schema": {
            "type": "object",
            "properties": {
                "data": {
                    "type": "string",
                    "description": "Texte à formater.",
                },
                "format_type": {
                    "type": "string",
                    "enum": ["markdown", "uppercase", "json"],
                    "description": "Format cible.",
                },
            },
            "required": ["data"],
        },
    },
]

# Mapping nom → fonction Python
HANDLERS = {
    "get_current_datetime": get_current_datetime,
    "calculate": calculate,
    "search_knowledge_base": search_knowledge_base,
    "format_output": format_output,
}
