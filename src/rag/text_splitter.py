
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config.settings import CHUNK_SIZE, CHUNK_OVERLAP


class TextSplitter:

    def __init__(self):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        )

    def split_text(self, text):

        return self.splitter.split_text(text)

    def split_documents(self, documents):

        chunks = []

        for document in documents:

            page_chunks = self.split_text(
                document["text"]
            )

            for chunk in page_chunks:
                chunks.append({
                    "page": document["page"],
                    "text": chunk
                })

        return chunks
