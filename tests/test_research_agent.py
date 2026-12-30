
import unittest
from unittest.mock import MagicMock

from src.agents.research_agent import ResearchAgent


class TestResearchAgent(unittest.TestCase):

    def setUp(self):
        self.mock_llm = MagicMock()
        self.mock_llm.is_configured.return_value = True
        self.mock_llm.generate_response.return_value = (
            "Artificial Intelligence enables machines "
            "to perform intelligent tasks."
        )

        self.agent = ResearchAgent(self.mock_llm)

    def test_successful_research(self):
        result = self.agent.research(
            "Explain Artificial Intelligence"
        )

        self.assertTrue(result["success"])
        self.assertEqual(result["status"], "completed")
        self.assertIn("Artificial Intelligence", result["response"])

    def test_research_with_context(self):
        result = self.agent.research(
            "Explain RAG",
            context="RAG combines retrieval and generation."
        )

        self.assertTrue(result["success"])
        self.mock_llm.generate_response.assert_called_once()

    def test_empty_query(self):
        with self.assertRaises(ValueError):
            self.agent.research("")

    def test_invalid_query_type(self):
        with self.assertRaises(ValueError):
            self.agent.research(123)

    def test_invalid_context_type(self):
        with self.assertRaises(ValueError):
            self.agent.research(
                "Explain AI",
                context=123
            )

    def test_research_without_api_configuration(self):
        self.mock_llm.is_configured.return_value = False

        result = self.agent.research("Explain AI")

        self.assertFalse(result["success"])
        self.assertEqual(result["status"], "failed")
        self.assertTrue(result["errors"])


if __name__ == "__main__":
    unittest.main()
