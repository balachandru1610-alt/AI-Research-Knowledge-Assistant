
from pathlib import Path

from langchain_community.vectorstores import FAISS

from config.settings import VECTOR_STORE_PATH


class VectorStoreManager:

    def __init__(self, embeddings):

        if embeddings is None:
            raise ValueError(
                "Embeddings configuration is required."
            )

        self.embeddings = embeddings
        self.vector_store = None

    def create_store(self, texts, metadatas=None):

        if not isinstance(texts, list):
            raise TypeError(
                "Texts must be provided as a list."
            )

        if not texts:
            raise ValueError(
                "No text provided for indexing."
            )

        if not all(
            isinstance(text, str) and text.strip()
            for text in texts
        ):
            raise ValueError(
                "All texts must be non-empty strings."
            )

        if metadatas is not None:

            if not isinstance(metadatas, list):
                raise TypeError(
                    "Metadata must be provided as a list."
                )

            if len(metadatas) != len(texts):
                raise ValueError(
                    "Metadata count must match text count."
                )

        self.vector_store = FAISS.from_texts(
            texts=texts,
            embedding=self.embeddings,
            metadatas=metadatas
        )

        return self.vector_store

    def save_store(self):

        if self.vector_store is None:
            raise ValueError(
                "Vector store has not been created."
            )

        store_path = Path(VECTOR_STORE_PATH)

        store_path.mkdir(
            parents=True,
            exist_ok=True
        )

        self.vector_store.save_local(
            str(store_path)
        )

        return True

    def load_store(self):

        store_path = Path(VECTOR_STORE_PATH)

        if not store_path.exists():
            raise FileNotFoundError(
                "Vector store directory does not exist."
            )

        if not store_path.is_dir():
            raise ValueError(
                "Vector store path is not a directory."
            )

        index_file = store_path / "index.faiss"
        metadata_file = store_path / "index.pkl"

        if not index_file.exists() or not metadata_file.exists():
            raise FileNotFoundError(
                "FAISS index files are missing."
            )

        # Only load indexes created and controlled by this project.
        # Never load untrusted FAISS pickle files.
        self.vector_store = FAISS.load_local(
            str(store_path),
            self.embeddings,
            allow_dangerous_deserialization=True
        )

        return self.vector_store
