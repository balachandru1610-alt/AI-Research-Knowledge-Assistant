
import unittest

from src.tools.tool_registry import ToolRegistry


class TestTools(unittest.TestCase):

    def setUp(self):
        self.registry = ToolRegistry()

    def test_tool_list(self):
        tools = self.registry.list_tools()

        self.assertIn("calculator", tools)
        self.assertIn("document_search", tools)

    def test_calculator_addition(self):
        calculator = self.registry.get_tool("calculator")
        result = calculator.calculate("10 + 20")

        self.assertTrue(result["success"])
        self.assertEqual(result["result"], 30)

    def test_calculator_invalid_expression(self):
        calculator = self.registry.get_tool("calculator")
        result = calculator.calculate("invalid")

        self.assertFalse(result["success"])

    def test_document_search_without_retriever(self):
        search_tool = self.registry.get_tool("document_search")
        result = search_tool.search("AI research")

        self.assertFalse(result["success"])


if __name__ == "__main__":
    unittest.main()
