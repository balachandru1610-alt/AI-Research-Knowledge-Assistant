
class DocumentSearchTool:

    def __init__(self, retriever=None):
        self.retriever = retriever

    def search(self, query: str):
        if not query.strip():
            return {
                "success": False,
                "results": [],
                "message": "Search query cannot be empty."
            }

        if self.retriever is None:
            return {
                "success": False,
                "results": [],
                "message": "Document retriever is not configured."
            }

        try:
            documents = self.retriever.search(query)

            results = [
                {
                    "content": document.page_content,
                    "metadata": document.metadata
                }
                for document in documents
            ]

            return {
                "success": True,
                "results": results,
                "message": "Document search completed."
            }

        except Exception as error:
            return {
                "success": False,
                "results": [],
                "message": str(error)
            }
