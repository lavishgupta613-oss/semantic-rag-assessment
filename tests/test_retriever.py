from app.ingestion import IngestionPipeline
from app.query_expander import QueryExpander
from app.retriever import Retriever


def test_retrieval_pipeline():

    pipeline = IngestionPipeline(
        "data/technical_docs.txt"
    )

    (
        documents,
        embedding_service,
        vector_store
    ) = pipeline.ingest()

    retriever = Retriever(
        embedding_service,
        vector_store,
        QueryExpander()
    )

    results = retriever.retrieve_raw(
        "How does the system handle peak load?"
    )

    assert len(results) == 3