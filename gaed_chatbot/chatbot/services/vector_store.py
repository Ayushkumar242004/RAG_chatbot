import faiss
import numpy as np


class VectorStore:
    def __init__(self, dim):
        self.index = faiss.IndexFlatL2(dim)
        self.metadata = []

    def add_embeddings(self, embeddings, chunks):
        """
        embeddings: list of vectors
        chunks: list of text or dict
        """
        vectors = np.array(embeddings).astype("float32")

        self.index.add(vectors)

        for chunk in chunks:
            if isinstance(chunk, dict):
                self.metadata.append(chunk)
            else:
                self.metadata.append({"text": chunk})

    def search(self, query_embedding, k=3):
        query_vector = np.array([query_embedding]).astype("float32")

        distances, indices = self.index.search(query_vector, k)

        results = []
        for idx in indices[0]:
            if idx < len(self.metadata):
                results.append(self.metadata[idx])

        return results