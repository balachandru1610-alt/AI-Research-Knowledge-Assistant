
from langchain_openai import OpenAIEmbeddings

from config.settings import (
    OPENAI_API_KEY,
    EMBEDDING_MODEL
)


class EmbeddingManager:

    def __init__(self):

        self.embeddings = None

        api_key = (
            OPENAI_API_KEY.strip()
            if isinstance(OPENAI_API_KEY, str)
            else ""
        )

        if api_key:

            self.embeddings = OpenAIEmbeddings(
                model=EMBEDDING_MODEL,
                api_key=api_key
            )

    def is_configured(self):

        return self.embeddings is not None

    def get_embeddings(self):

        if not self.is_configured():
            raise ValueError(
                "OpenAI API key is not configured."
            )

        return self.embeddings

    def embed_documents(self, texts):

        if not self.is_configured():
            raise ValueError(
                "OpenAI API key is not configured."
            )

        if not isinstance(texts, list):
            raise TypeError(
                "Texts must be provided as a list."
            )

        if not texts:
            raise ValueError(
                "At least one text is required for embedding."
            )

        if not all(
            isinstance(text, str) and text.strip()
            for text in texts
        ):
            raise ValueError(
                "All texts must be non-empty strings."
            )

        return self.embeddings.embed_documents(texts)

    def embed_query(self, text):

        if not self.is_configured():
            raise ValueError(
                "OpenAI API key is not configured."
            )

        if not isinstance(text, str):
            raise TypeError(
                "Query must be a string."
            )

        if not text.strip():
            raise ValueError(
                "Query cannot be empty."
            )

        return self.embeddings.embed_query(text.strip())
