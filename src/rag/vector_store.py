
from pathlib import Path

from langchain_community.vectorstores import FAISS

from config.settings import VECTOR_STORE_PATH


class VectorStoreManager:

    def __init__(self, embeddings):
        self.embeddings = embeddings
        self.vector_store = None

    def create_store(self, texts):

        if not texts:
            raise ValueError("No text provided for indexing.")

        self.vector_store = FAISS.from_texts(
            texts=texts,
            embedding=self.embeddings
        )

        return self.vector_store

    def save_store(self):

        if self.vector_store is None:
            raise ValueError("Vector store has not been created.")

        Path(VECTOR_STORE_PATH).mkdir(
            parents=True,
            exist_ok=True
        )

        self.vector_store.save_local(VECTOR_STORE_PATH)

    def load_store(self):

        if not Path(VECTOR_STORE_PATH).exists():
            raise FileNotFoundError(
                "Vector store directory does not exist."
            )

        self.vector_store = FAISS.load_local(
            VECTOR_STORE_PATH,
            self.embeddings,
            allow_dangerous_deserialization=False
        )

        return self.vector_store
