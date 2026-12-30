
import unittest
from unittest.mock import patch, MagicMock

from src.llm.llm_client import LLMClient


class TestLLMClient(unittest.TestCase):

    @patch("src.llm.llm_client.OPENAI_API_KEY", "")
    def test_client_without_api_key(self):
        llm = LLMClient()

        self.assertFalse(llm.is_configured())

    @patch("src.llm.llm_client.OPENAI_API_KEY", "")
    def test_empty_prompt(self):
        llm = LLMClient()

        result = llm.generate_response("")

        self.assertEqual(
            result,
            "Error: Prompt must be a non-empty string."
        )

    @patch("src.llm.llm_client.OPENAI_API_KEY", "")
    def test_whitespace_prompt(self):
        llm = LLMClient()

        result = llm.generate_response("   ")

        self.assertEqual(
            result,
            "Error: Prompt must be a non-empty string."
        )

    @patch("src.llm.llm_client.OPENAI_API_KEY", "")
    def test_invalid_prompt_type(self):
        llm = LLMClient()

        result = llm.generate_response(123)

        self.assertEqual(
            result,
            "Error: Prompt must be a non-empty string."
        )

    @patch("src.llm.llm_client.OPENAI_API_KEY", "")
    def test_missing_api_key_message(self):
        llm = LLMClient()

        result = llm.generate_response("Hello")

        self.assertIn(
            "OpenAI API key is not configured",
            result
        )

    
    @patch("src.llm.llm_client.OPENAI_API_KEY", "test-api-key")
    @patch("src.llm.llm_client.OpenAI")
    def test_successful_response(self, mock_openai):
        mock_client = MagicMock()
        mock_openai.return_value = mock_client

        mock_response = MagicMock()
        mock_response.choices[0].message.content = (
            "Artificial Intelligence enables machines "
            "to perform intelligent tasks."
        )

        mock_client.chat.completions.create.return_value = (
            mock_response
        )

        llm = LLMClient()
        result = llm.generate_response(
            "Explain Artificial Intelligence"
        )

        self.assertEqual(
            result,
            "Artificial Intelligence enables machines "
            "to perform intelligent tasks."
        )

        mock_client.chat.completions.create.assert_called_once()

    @patch("src.llm.llm_client.OPENAI_API_KEY", "test-api-key")
    @patch("src.llm.llm_client.OpenAI")
    def test_empty_api_response(self, mock_openai):
        mock_client = MagicMock()
        mock_openai.return_value = mock_client

        mock_response = MagicMock()
        mock_response.choices[0].message.content = None

        mock_client.chat.completions.create.return_value = (
            mock_response
        )

        llm = LLMClient()
        result = llm.generate_response("Hello")

        self.assertEqual(
            result,
            "Error: The LLM returned an empty response."
        )



    @patch("src.llm.llm_client.OPENAI_API_KEY", "test-api-key")
    @patch("src.llm.llm_client.OpenAI")
    def test_api_error_handling(self, mock_openai):
        mock_client = MagicMock()
        mock_openai.return_value = mock_client

        mock_client.chat.completions.create.side_effect = (
            Exception("Mock API failure")
        )

        llm = LLMClient()
        result = llm.generate_response("Hello")

        self.assertIn(
            "Unexpected LLM Error:",
            result
        )

        self.assertIn(
            "Mock API failure",
            result
        )



if __name__ == "__main__":
    unittest.main()
