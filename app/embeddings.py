from sentence_transformers import SentenceTransformer
import numpy as np


class MockTextEmbeddingModel:
    """
    Mock version of Vertex AI TextEmbeddingModel
    """

    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def get_embeddings(self, texts):
        embeddings = self.model.encode(texts)

        return [
            {
                "values": embedding.tolist()
            }
            for embedding in embeddings
        ]


class EmbeddingService:

    def __init__(self):
        self.embedding_model = MockTextEmbeddingModel()

    def embed_documents(self, documents):
        response = self.embedding_model.get_embeddings(documents)

        return np.array([
            item["values"]
            for item in response
        ]).astype("float32")

    def embed_query(self, query):
        response = self.embedding_model.get_embeddings([query])

        return np.array(
            response[0]["values"]
        ).astype("float32")