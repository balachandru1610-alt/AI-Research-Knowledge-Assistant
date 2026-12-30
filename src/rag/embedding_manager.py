
from langchain_openai import OpenAIEmbeddings

from config.settings import (
    OPENAI_API_KEY,
    EMBEDDING_MODEL
)


class EmbeddingManager:

    def __init__(self):

        self.embeddings = None

        if OPENAI_API_KEY:
            self.embeddings = OpenAIEmbeddings(
                model=EMBEDDING_MODEL,
                api_key=OPENAI_API_KEY
            )

    def is_configured(self):
        return self.embeddings is not None

    def get_embeddings(self):

        if not self.is_configured():
            raise ValueError(
                "OpenAI API key is not configured."
            )

        return self.embeddings
