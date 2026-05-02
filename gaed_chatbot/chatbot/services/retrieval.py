from chatbot.services.embeddings import generate_embeddings


class Retriever:
    def __init__(self, vector_store):
        self.vector_store = vector_store

    def retrieve(self, query, k=3):
        """
        query: user input string
        k: number of results
        """

        # Step 1: Convert query → embedding
        query_embedding = generate_embeddings([query])[0]

        # Step 2: Search FAISS
        results = self.vector_store.search(query_embedding, k=k)

        return results