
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

        self.documents = []
        self.chunks = []

    def process_pdf(self, file_path):

        # Check API configuration
        if not self.embedding_manager.is_configured():
            raise ValueError(
                "Configure OpenAI API key before processing documents."
            )

        # Load PDF
        documents = self.loader.load_pdf(file_path)

        if not documents:
            raise ValueError(
                "No extractable text found in the PDF."
            )

        # Split documents into chunks
        chunks = self.splitter.split_documents(documents)

        if not chunks:
            raise ValueError(
                "No text chunks were generated."
            )

        # Extract chunk text
        texts = [
            chunk["text"]
            for chunk in chunks
        ]

        # Preserve page metadata
        metadatas = [
            {"page": chunk["page"]}
            for chunk in chunks
        ]

        # Initialize embeddings
        embeddings = self.embedding_manager.get_embeddings()

        # Create FAISS vector store
        self.vector_manager = VectorStoreManager(
            embeddings
        )

        vector_store = self.vector_manager.create_store(
            texts,
            metadatas
        )

        # Save vector store
        self.vector_manager.save_store()

        # Initialize retriever
        self.retriever = DocumentRetriever(
            vector_store
        )

        # Store processing information
        self.documents = documents
        self.chunks = chunks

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

        return self.retriever.retrieve(
            question,
            k
        )
