
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config.settings import CHUNK_SIZE, CHUNK_OVERLAP


class TextSplitter:

    def __init__(self):

        # Validate chunk configuration
        if not isinstance(CHUNK_SIZE, int) or CHUNK_SIZE <= 0:
            raise ValueError(
                "CHUNK_SIZE must be a positive integer."
            )

        if not isinstance(CHUNK_OVERLAP, int) or CHUNK_OVERLAP < 0:
            raise ValueError(
                "CHUNK_OVERLAP must be a non-negative integer."
            )

        if CHUNK_OVERLAP >= CHUNK_SIZE:
            raise ValueError(
                "CHUNK_OVERLAP must be smaller than CHUNK_SIZE."
            )

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
            length_function=len,
            separators=["\n\n", "\n", " ", ""]
        )

    def split_text(self, text):

        if not isinstance(text, str):
            raise TypeError(
                "Input text must be a string."
            )

        if not text.strip():
            return []

        return self.splitter.split_text(
            text.strip()
        )

    def split_documents(self, documents):

        if not isinstance(documents, list):
            raise TypeError(
                "Documents must be provided as a list."
            )

        chunks = []

        for document in documents:

            if not isinstance(document, dict):
                raise ValueError(
                    "Each document must be a dictionary."
                )

            if "page" not in document or "text" not in document:
                raise ValueError(
                    "Each document must contain page and text fields."
                )

            page_number = document["page"]
            text = document["text"]

            if not isinstance(page_number, int) or page_number <= 0:
                raise ValueError(
                    "Document page number must be a positive integer."
                )

            if not isinstance(text, str):
                raise TypeError(
                    "Document text must be a string."
                )

            page_chunks = self.split_text(text)

            for chunk in page_chunks:

                chunks.append({
                    "page": page_number,
                    "text": chunk
                })

        return chunks
