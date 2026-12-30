
class DocumentRetriever:

    def __init__(self, vector_store):
        self.vector_store = vector_store

    def retrieve(self, question, k=4):

        if self.vector_store is None:
            raise ValueError("Vector store is not initialized.")

        return self.vector_store.similarity_search(
            question,
            k=k
        )
