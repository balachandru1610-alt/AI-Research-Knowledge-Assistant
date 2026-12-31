import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Application Settings
APP_NAME = "AI Research & Knowledge Assistant"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = (
    "Generative AI application with LLM, RAG and AI Agents"
)

# OpenAI Configuration
try:
    import streamlit as st

    OPENAI_API_KEY = st.secrets.get(
        "OPENAI_API_KEY",
        os.getenv("OPENAI_API_KEY", "")
    )

    OPENAI_MODEL = st.secrets.get(
        "OPENAI_MODEL",
        os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    )

    EMBEDDING_MODEL = st.secrets.get(
        "EMBEDDING_MODEL",
        os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")
    )

except Exception:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    EMBEDDING_MODEL = os.getenv(
        "EMBEDDING_MODEL",
        "text-embedding-3-small"
    )

# Groq API Configuration
try:
    GROQ_API_KEY = st.secrets.get(
        "GROQ_API_KEY",
        os.getenv("GROQ_API_KEY", "")
    )

    GROQ_MODEL = st.secrets.get(
        "GROQ_MODEL",
        os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
    )

except Exception:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
    GROQ_MODEL = os.getenv(
        "GROQ_MODEL",
        "openai/gpt-oss-20b"
    )


# Vector Database Configuration
VECTOR_STORE_PATH = "data/vector_store"

# Document Configuration
DOCUMENTS_PATH = "data/documents"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Database Configuration
DATABASE_PATH = "data/chat_history.db"

# Application Configuration
DEBUG = os.getenv("DEBUG", "False").lower() == "true"
