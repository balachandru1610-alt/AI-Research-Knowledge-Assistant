
from openai import OpenAI
from openai import APIError, AuthenticationError, RateLimitError

from config.settings import OPENAI_API_KEY, OPENAI_MODEL


class LLMClient:

    def __init__(self):
        self.client = None
        self.model = OPENAI_MODEL

        api_key = OPENAI_API_KEY.strip()

        if api_key:
            self.client = OpenAI(
                api_key=api_key
            )

    def is_configured(self):
        return self.client is not None

    def generate_response(self, prompt):

        # Validate prompt
        if not isinstance(prompt, str) or not prompt.strip():
            return "Error: Prompt must be a non-empty string."

        # Check API configuration
        if not self.is_configured():
            return (
                "OpenAI API key is not configured. "
                "Please configure OPENAI_API_KEY in the .env file."
            )

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": prompt.strip()
                    }
                ],
                temperature=0.7
            )

            content = response.choices[0].message.content

            if not content:
                return "Error: The LLM returned an empty response."

            return content.strip()

        except AuthenticationError:
            return "LLM Error: Invalid OpenAI API key."

        except RateLimitError:
            return (
                "LLM Error: API rate limit or quota exceeded. "
                "Please check your OpenAI API account."
            )

        except APIError as error:
            return f"LLM API Error: {error}"

        except Exception as error:
            return f"Unexpected LLM Error: {error}"
