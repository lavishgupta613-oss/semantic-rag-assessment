from app.embeddings import EmbeddingService
from app.vector_store import VectorStore


class IngestionPipeline:

    def __init__(self, data_path):

        self.data_path = data_path

        self.embedding_service = EmbeddingService()

        self.vector_store = None

    def load_documents(self):

        with open(self.data_path, "r") as file:

            text = file.read()

        documents = [
            paragraph.strip()
            for paragraph in text.split("\n\n")
            if paragraph.strip()
        ]

        return documents

    def ingest(self):

        documents = self.load_documents()

        embeddings = self.embedding_service.embed_documents(
            documents
        )

        embedding_dimension = embeddings.shape[1]

        self.vector_store = VectorStore(
            embedding_dimension
        )

        self.vector_store.add_documents(
            embeddings,
            documents
        )

        return (
            documents,
            self.embedding_service,
            self.vector_store
        )