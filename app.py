
import streamlit as st

from config.settings import (
    APP_NAME,
    APP_VERSION,
    APP_DESCRIPTION,
    GROQ_API_KEY,
    OPENAI_API_KEY
)

from src.llm.llm_client import LLMClient
from src.agents.research_agent import ResearchAgent


# Page configuration
st.set_page_config(
    page_title=APP_NAME,
    page_icon="AI",
    layout="wide"
)

# Initialize application
st.title(APP_NAME)

st.caption(f"Version {APP_VERSION}")

st.write(APP_DESCRIPTION)

st.divider()


# Initialize LLM and Research Agent
llm_client = LLMClient()
research_agent = ResearchAgent(llm_client)


# AI provider configuration status
st.subheader("System Status")

# Temporary API configuration diagnostic
st.write(
    "Groq API Key:",
    "PRESENT" if GROQ_API_KEY else "MISSING"
)

st.write(
    "OpenAI API Key:",
    "PRESENT" if OPENAI_API_KEY else "MISSING"
)

if llm_client.is_configured():
    st.success(
        f"{llm_client.provider} AI provider is configured."
    )
    st.write(f"Selected Model: {llm_client.model}")
else:
    st.warning(
        "AI provider is not configured. "
        "Please configure GROQ_API_KEY in Streamlit Cloud Secrets."
    )


st.divider()


# Research Assistant interface
st.subheader("AI Research Assistant")

user_query = st.text_area(
    "Enter your research question:",
    placeholder="Example: What is Artificial Intelligence?",
    height=120
)

context = st.text_area(
    "Additional Context (Optional):",
    placeholder="Enter any additional information here...",
    height=100
)


if st.button("Generate Research Response", type="primary"):

    if not user_query.strip():

        st.error("Please enter a research question.")

    elif not llm_client.is_configured():

        st.warning(
            "AI response generation is currently unavailable. "
            "Please configure an AI provider API key first."
)

    else:

        with st.spinner("Generating research response..."):

            result = research_agent.research(
                query=user_query,
                context=context
            )

        if result["success"]:

            st.success("Research completed successfully.")

            st.subheader("Research Response")

            st.write(result["response"])

        else:

            st.error("Research request failed.")

            st.write(result["response"])

            if result["errors"]:
                for error in result["errors"]:
                    st.error(error)


st.divider()


# Planned features
st.subheader("Project Features")

st.markdown("""
- AI-powered Chatbot
- PDF Document Question Answering
- Retrieval-Augmented Generation (RAG)
- Semantic Search
- AI Agents
- Tool and Function Calling
- Chat History
""")

st.success("Application foundation initialized successfully.")
