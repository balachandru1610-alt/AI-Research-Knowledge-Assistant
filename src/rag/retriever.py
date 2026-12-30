
class DocumentRetriever:

    def __init__(self, vector_store):

        if vector_store is None:
            raise ValueError(
                "Vector store is required."
            )

        self.vector_store = vector_store

    def retrieve(self, question, k=4):

        # Validate vector store
        if self.vector_store is None:
            raise ValueError(
                "Vector store is not initialized."
            )

        # Validate question
        if not isinstance(question, str):
            raise TypeError(
                "Question must be a string."
            )

        if not question.strip():
            raise ValueError(
                "Question cannot be empty."
            )

        # Validate number of results
        if not isinstance(k, int) or isinstance(k, bool):
            raise TypeError(
                "Number of results must be an integer."
            )

        if k <= 0:
            raise ValueError(
                "Number of results must be greater than zero."
            )

        # Perform similarity search
        results = self.vector_store.similarity_search(
            question.strip(),
            k=k
        )

        return results
