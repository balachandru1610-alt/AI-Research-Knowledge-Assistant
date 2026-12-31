# System Architecture Diagram
## AI Research & Knowledge Assistant

```mermaid
flowchart TD
    A[User] --> B[Streamlit Frontend]
    B --> C[Application Backend]

    C --> D[Research Agent]
    C --> E[LLM Client]
    C --> F[RAG Pipeline]
    C --> G[Chat History]

    D --> H[Agent Executor]
    H --> I[Tool Registry]
    I --> J[Calculator Tool]
    I --> K[Document Search Tool]

    F --> L[Document Loader]
    L --> M[Text Splitter]
    M --> N[Embedding Manager]
    N --> O[FAISS Vector Store]
    O --> P[Document Retriever]

    P --> E
    E --> Q[OpenAI API]

    G --> R[SQLite Database]
    K --> P

    Q --> C
    C --> B
    B --> S[Response Display]

### Implementation Status

This diagram represents the planned overall system architecture. The current Streamlit application directly initializes the LLM Client and Research Agent. RAG, FAISS, tools, and SQLite chat history have individual implementations and tests, but their integration into the active Streamlit workflow has not yet been verified. Live OpenAI API connectivity also remains unverified because an API key has not been configured.
