
from src.tools.calculator_tool import CalculatorTool
from src.tools.document_search_tool import DocumentSearchTool


class ToolRegistry:

    def __init__(self, retriever=None):
        self.calculator = CalculatorTool()
        self.document_search = DocumentSearchTool(retriever)

        self.tools = {
            "calculator": self.calculator,
            "document_search": self.document_search
        }

    def get_tool(self, tool_name: str):
        return self.tools.get(tool_name)

    def list_tools(self):
        return list(self.tools.keys())
