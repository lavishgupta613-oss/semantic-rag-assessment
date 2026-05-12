class Retriever:

    def __init__(
        self,
        embedding_service,
        vector_store,
        query_expander=None
    ):
        self.embedding_service = embedding_service
        self.vector_store = vector_store
        self.query_expander = query_expander

    def retrieve_raw(
        self,
        query,
        top_k=3
    ):

        query_embedding = self.embedding_service.embed_query(
            query
        )

        return self.vector_store.similarity_search(
            query_embedding,
            top_k
        )

    def retrieve_expanded(
        self,
        query,
        top_k=3
    ):

        expanded_query = self.query_expander.expand_query(
            query
        )

        query_embedding = self.embedding_service.embed_query(
            expanded_query
        )

        return self.vector_store.similarity_search(
            query_embedding,
            top_k
        )