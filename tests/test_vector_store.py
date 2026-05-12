from app.vector_store import VectorStore
import numpy as np


def test_vector_store_search():

    store = VectorStore(3)

    embeddings = np.array([
        [1, 0, 0],
        [0, 1, 0]
    ]).astype("float32")

    docs = [
        "document one",
        "document two"
    ]

    store.add_documents(
        embeddings,
        docs
    )

    results = store.similarity_search(
        np.array([1, 0, 0]).astype("float32")
    )

    assert len(results) > 0