import json
from app.query_expander import QueryExpander
from app.retriever import Retriever


class BenchmarkRunner:

    def __init__(
        self,
        embedding_service,
        vector_store
    ):

        self.retriever = Retriever(
            embedding_service=embedding_service,
            vector_store=vector_store,
            query_expander=QueryExpander()
        )

    def run(self):

        queries = [

            "How does the system handle peak load?",

            "How is downtime prevented?",

            "How are requests routed efficiently?"
        ]

        benchmark_results = []

        for query in queries:

            raw_results = self.retriever.retrieve_raw(query)

            expanded_results = \
                self.retriever.retrieve_expanded(query)

            benchmark_results.append({

                "query": query,

                "strategy_a_raw_vector_search": [
                    item["document"]
                    for item in raw_results
                ],

                "strategy_b_ai_enhanced_search": [
                    item["document"]
                    for item in expanded_results
                ]
            })

        with open(
            "outputs/benchmark_results.json",
            "w"
        ) as file:

            json.dump(
                benchmark_results,
                file,
                indent=4
            )

        return benchmark_results