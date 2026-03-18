"""Tests unitaires (sans appel API réel — utilise des mocks)."""
import unittest
from unittest.mock import MagicMock, patch
from src.tools.custom_tools import calculate, get_current_datetime, format_output


class TestTools(unittest.TestCase):

    def test_calculate_addition(self):
        assert calculate("2 + 2") == "4"

    def test_calculate_sqrt(self):
        assert calculate("sqrt(25)") == "5.0"

    def test_calculate_invalid(self):
        result = calculate("import os")
        assert "Erreur" in result

    def test_get_current_datetime(self):
        result = get_current_datetime()
        assert len(result) > 0

    def test_format_output_uppercase(self):
        result = format_output("bonjour", "uppercase")
        assert result == "BONJOUR"

    def test_format_output_markdown(self):
        result = format_output("test", "markdown")
        assert "**Résultat :**" in result


class TestBaseAgentMocked(unittest.TestCase):

    @patch("src.agents.base_agent.anthropic.Anthropic")
    def test_chat_returns_text(self, mock_anthropic):
        from src.agents.base_agent import BaseAgent

        # Mock de la réponse API
        mock_block = MagicMock()
        mock_block.type = "text"
        mock_block.text = "Réponse de test"

        mock_response = MagicMock()
        mock_response.content = [mock_block]
        mock_response.stop_reason = "end_turn"

        mock_anthropic.return_value.messages.create.return_value = mock_response

        agent = BaseAgent()
        result = agent.chat("Bonjour")
        assert result == "Réponse de test"
        assert len(agent.history) == 2


if __name__ == "__main__":
    unittest.main()
