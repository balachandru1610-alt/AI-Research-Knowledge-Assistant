
from openai import OpenAI
from openai import APIError, AuthenticationError, RateLimitError

from config.settings import (
    GROQ_API_KEY,
    GROQ_MODEL,
    OPENAI_API_KEY,
    OPENAI_MODEL
)


class LLMClient:

    def __init__(self):
        self.client = None
        self.model = None
        self.provider = None

        groq_key = (GROQ_API_KEY or "").strip()
        openai_key = (OPENAI_API_KEY or "").strip()

        # Prefer Groq
        if groq_key:
            self.client = OpenAI(
                api_key=groq_key,
                base_url="https://api.groq.com/openai/v1"
            )
            self.model = GROQ_MODEL
            self.provider = "Groq"

        # OpenAI fallback
        elif openai_key:
            self.client = OpenAI(
                api_key=openai_key
            )
            self.model = OPENAI_MODEL
            self.provider = "OpenAI"

    def is_configured(self):
        return self.client is not None

    def generate_response(self, prompt):

        if not isinstance(prompt, str) or not prompt.strip():
            return "Error: Prompt must be a non-empty string."

        if not self.is_configured():
            return (
                "AI API key is not configured. "
                "Please configure an AI provider API key."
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
            return f"LLM Error: Invalid {self.provider} API key."

        except RateLimitError:
            return (
                f"LLM Error: {self.provider} rate limit or quota exceeded. "
                "Please check your provider account."
            )

        except APIError as error:
            return f"LLM API Error: {error}"

        except Exception as error:
            return f"Unexpected LLM Error: {error}"
