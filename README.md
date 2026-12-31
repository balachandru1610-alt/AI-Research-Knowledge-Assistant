
# AI Research & Knowledge Assistant

## Project Overview

The AI Research & Knowledge Assistant is a Generative AI application designed to help users research topics, interact with documents, retrieve relevant information, and maintain conversation history.

The application uses Large Language Models, Retrieval-Augmented Generation (RAG), vector databases, and AI agents to provide intelligent research assistance.

## Key Features

- AI-powered question answering
- PDF document upload and processing
- Retrieval-Augmented Generation (RAG)
- Document search using FAISS
- AI research agent
- Calculator tool integration
- SQLite chat history management
- Document metadata storage
- Streamlit user interface

## Technologies Used

- Python
- Streamlit
- OpenAI API
- LangChain
- FAISS
- SQLite
- PyPDF
- Pandas
- NumPy

## Project Structure

```text
PROJECT_06_Codomax_GenAI_Capstone/
|
|-- app.py
|-- requirements.txt
|-- README.md
|-- .env.example
|
|-- config/
|-- src/
|   |-- llm/
|   |-- rag/
|   |-- agents/
|   |-- tools/
|   |-- database/
|   |-- utils/
|
|-- data/
|   |-- documents/
|   |-- vector_store/
|
|-- tests/
|-- scripts/
|-- docs/
|-- logs/
```

## Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the project folder

```bash
cd PROJECT_06_Codomax_GenAI_Capstone
```

### 3. Create virtual environment

```bash
python -m venv .venv
```

### 4. Activate virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file using `.env.example`.

Add your OpenAI API key:

```text
OPENAI_API_KEY=your_api_key_here
```

Never publish your actual API key.

## Run the Application

```bash
streamlit run app.py
```

## Run Tests

```bash
python -m unittest discover -s tests -v
```

## Project Status

Core application foundation and individual modules implemented. Automated testing completed successfully (34/34 tests passed). Streamlit application startup verified. Full end-to-end integration of all features, live OpenAI API testing, GitHub publishing, and deployment are pending.

## Author

Codomax Generative AI Internship Project
