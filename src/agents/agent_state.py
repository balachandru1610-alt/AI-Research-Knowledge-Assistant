
from dataclasses import dataclass, field
from typing import Any, Optional


@dataclass
class AgentState:

    user_query: str = ""
    context: str = ""
    selected_tool: Optional[str] = None
    tool_result: Any = None
    final_response: str = ""
    status: str = "initialized"
    errors: list = field(default_factory=list)
