
from src.agents.agent_executor import AgentExecutor


class ResearchAgent:

    def __init__(self, llm_client):
        self.executor = AgentExecutor(llm_client)

    def research(self, query, context=""):

        # Validate research query
        if not isinstance(query, str) or not query.strip():
            raise ValueError(
                "A valid research question is required."
            )

        if not isinstance(context, str):
            raise ValueError(
                "Research context must be a string."
            )

        # Execute research request
        state = self.executor.execute(
            user_query=query.strip(),
            context=context
        )

        # Return structured research result
        return {
            "success": state.status == "completed",
            "query": query.strip(),
            "response": state.final_response,
            "status": state.status,
            "errors": state.errors
        }
