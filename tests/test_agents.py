
import unittest

from src.agents.agent_state import AgentState
from unittest.mock import MagicMock
from src.agents.agent_executor import AgentExecutor


class TestAgentState(unittest.TestCase):

    def test_agent_state_initialization(self):
        state = AgentState(user_query="Test research question")

        self.assertEqual(
            state.user_query,
            "Test research question"
        )

        self.assertEqual(state.status, "initialized")
        self.assertEqual(state.errors, [])

    def test_agent_state_context(self):
        state = AgentState(
            user_query="Explain RAG",
            context="RAG uses retrieved documents."
        )

        self.assertEqual(
            state.context,
            "RAG uses retrieved documents."
        )



class TestAgentExecutor(unittest.TestCase):

    def test_successful_execution(self):
        mock_llm = MagicMock()
        mock_llm.is_configured.return_value = True
        mock_llm.generate_response.return_value = (
            "RAG combines retrieval and generation."
        )

        executor = AgentExecutor(mock_llm)

        state = executor.execute("Explain RAG")

        self.assertEqual(state.status, "completed")
        self.assertEqual(
            state.final_response,
            "RAG combines retrieval and generation."
        )
        self.assertEqual(state.errors, [])

    def test_execution_without_api_configuration(self):
        mock_llm = MagicMock()
        mock_llm.is_configured.return_value = False

        executor = AgentExecutor(mock_llm)

        state = executor.execute("Explain AI")

        self.assertEqual(state.status, "failed")
        self.assertIn(
            "OpenAI API key is not configured.",
            state.errors
        )

        mock_llm.generate_response.assert_not_called()

    def test_empty_query(self):
        mock_llm = MagicMock()
        mock_llm.is_configured.return_value = True

        executor = AgentExecutor(mock_llm)

        state = executor.execute("")

        self.assertEqual(state.status, "failed")
        self.assertIn(
            "User query must be a non-empty string.",
            state.errors
        )

    def test_llm_error_handling(self):
        mock_llm = MagicMock()
        mock_llm.is_configured.return_value = True
        mock_llm.generate_response.return_value = (
            "LLM Error: Mock API failure"
        )

        executor = AgentExecutor(mock_llm)

        state = executor.execute("Explain AI")

        self.assertEqual(state.status, "failed")
        self.assertIn(
            "LLM Error: Mock API failure",
            state.errors
        )


if __name__ == "__main__":
    unittest.main()
