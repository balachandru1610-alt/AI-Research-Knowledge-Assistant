
from src.rag.document_loader import DocumentLoader
from src.rag.text_splitter import TextSplitter
from src.rag.embedding_manager import EmbeddingManager
from src.rag.vector_store import VectorStoreManager
from src.rag.retriever import DocumentRetriever


class RAGPipeline:

    def __init__(self):

        self.loader = DocumentLoader()
        self.splitter = TextSplitter()
        self.embedding_manager = EmbeddingManager()

        self.vector_manager = None
        self.retriever = None

    def process_pdf(self, file_path):

        if not self.embedding_manager.is_configured():
            raise ValueError(
                "Configure OpenAI API key before processing documents."
            )

        documents = self.loader.load_pdf(file_path)

        if not documents:
            raise ValueError(
                "No extractable text found in the PDF."
            )

        chunks = self.splitter.split_documents(documents)

        if not chunks:
            raise ValueError(
                "No text chunks were generated."
            )

        texts = [chunk["text"] for chunk in chunks]

        embeddings = self.embedding_manager.get_embeddings()

        self.vector_manager = VectorStoreManager(embeddings)

        vector_store = self.vector_manager.create_store(texts)

        self.vector_manager.save_store()

        self.retriever = DocumentRetriever(vector_store)

        return {
            "pages": len(documents),
            "chunks": len(chunks),
            "status": "success"
        }

    def search(self, question, k=4):

        if self.retriever is None:
            raise ValueError(
                "Process a PDF before searching."
            )

        return self.retriever.retrieve(question, k)
