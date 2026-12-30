
class CalculatorTool:

    @staticmethod
    def calculate(expression: str):
        try:
            allowed_characters = "0123456789+-*/(). "

            if not expression or not all(
                char in allowed_characters for char in expression
            ):
                return {
                    "success": False,
                    "result": None,
                    "message": "Invalid mathematical expression."
                }

            result = eval(expression, {"__builtins__": {}}, {})

            return {
                "success": True,
                "result": result,
                "message": "Calculation completed successfully."
            }

        except Exception as error:
            return {
                "success": False,
                "result": None,
                "message": str(error)
            }
