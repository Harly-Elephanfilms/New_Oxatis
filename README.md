# New_Oxatis — Framework d'Agents IA

Projet de base pour construire des agents IA avec l'API Claude (Anthropic).

## Structure

```
New_Oxatis/
├── main.py                    # Point d'entrée interactif
├── requirements.txt
├── .env.example               # Modèle de configuration
├── src/
│   ├── config.py              # Configuration & modèles
│   ├── agents/
│   │   ├── base_agent.py      # Agent conversationnel avec mémoire
│   │   ├── tool_agent.py      # Agent avec outils (boucle agentique)
│   │   └── multi_agent.py     # Orchestrateur + sous-agents
│   ├── tools/
│   │   └── custom_tools.py    # Outils prêts à l'emploi
│   └── examples/
│       ├── simple_query.py    # Exemple 1 : conversation simple
│       ├── tool_use_example.py # Exemple 2 : outils
│       ├── streaming_example.py # Exemple 3 : streaming
│       └── multi_agent_example.py # Exemple 4 : multi-agents
└── tests/
    └── test_agents.py         # Tests unitaires
```

## Installation

```bash
# 1. Cloner le repo
git clone https://github.com/VOTRE_USER/New_Oxatis.git
cd New_Oxatis

# 2. Installer les dépendances
pip install -r requirements.txt

# 3. Configurer la clé API
cp .env.example .env
# Éditer .env et renseigner ANTHROPIC_API_KEY
```

## Utilisation

### Mode interactif
```bash
python main.py
```

### Exemples
```bash
python -m src.examples.simple_query
python -m src.examples.tool_use_example
python -m src.examples.streaming_example
python -m src.examples.multi_agent_example
```

### Tests
```bash
python -m pytest tests/ -v
```

## Agents disponibles

| Agent | Description |
|-------|-------------|
| `BaseAgent` | Conversation simple avec mémoire, streaming supporté |
| `ToolAgent` | Boucle agentique avec outils personnalisables |
| `MultiAgent` | Orchestrateur qui délègue à des sous-agents spécialisés |

## Outils intégrés

| Outil | Description |
|-------|-------------|
| `get_current_datetime` | Date et heure actuelles |
| `calculate` | Calcul mathématique sécurisé |
| `search_knowledge_base` | Recherche dans une base de connaissances |
| `format_output` | Formatage texte (markdown, JSON, uppercase) |

## Modèles

- **Claude Opus 4.6** (`claude-opus-4-6`) — Par défaut, le plus puissant
- **Claude Sonnet 4.6** (`claude-sonnet-4-6`) — Équilibre vitesse/intelligence
- **Claude Haiku 4.5** (`claude-haiku-4-5`) — Rapide et économique

## Clé API

Obtenir une clé sur [console.anthropic.com](https://console.anthropic.com).
