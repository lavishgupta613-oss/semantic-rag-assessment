import faiss
import numpy as np


class VectorStore:

    def __init__(self, embedding_dimension):
        self.index = faiss.IndexFlatIP(embedding_dimension)
        self.documents = []

    def add_documents(self, embeddings, documents):

        embeddings = np.array(embeddings).astype("float32")

        faiss.normalize_L2(embeddings)

        self.index.add(embeddings)

        self.documents.extend(documents)

    def similarity_search(self, query_embedding, top_k=3):

        query_embedding = np.array(
            [query_embedding]
        ).astype("float32")

        faiss.normalize_L2(query_embedding)

        scores, indices = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for score, idx in zip(scores[0], indices[0]):

            results.append({
                "document": self.documents[idx],
                "score": float(score)
            })

        return results