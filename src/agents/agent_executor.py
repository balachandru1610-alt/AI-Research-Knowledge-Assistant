
from src.agents.agent_state import AgentState


class AgentExecutor:

    def __init__(self, llm_client):
        self.llm_client = llm_client

    def execute(self, user_query, context=""):

        state = AgentState(
            user_query=user_query,
            context=context,
            status="processing"
        )

        try:
            # Validate user query
            if not isinstance(user_query, str) or not user_query.strip():
                raise ValueError(
                    "User query must be a non-empty string."
                )

            # Prepare LLM prompt
            prompt = f"""
You are an intelligent research assistant.

Context:
{context}

User Question:
{user_query}

Provide a clear and accurate answer.
"""

            # Check LLM configuration
            if not self.llm_client.is_configured():
                state.status = "failed"
                state.errors.append(
                    "OpenAI API key is not configured."
                )
                state.final_response = (
                    "LLM is not configured. Please configure "
                    "your OpenAI API key."
                )
                return state

            # Generate response
            response = self.llm_client.generate_response(prompt)

            # Detect LLM errors
            if response.startswith(
                ("LLM Error:", "LLM API Error:", "Unexpected LLM Error:")
            ):
                raise RuntimeError(response)

            if response.startswith("Error:"):
                raise RuntimeError(response)

            state.final_response = response
            state.status = "completed"

        except Exception as error:
            state.errors.append(str(error))
            state.status = "failed"
            state.final_response = (
                "An error occurred while processing your request."
            )

        return state
