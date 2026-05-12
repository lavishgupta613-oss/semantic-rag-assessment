from app.ingestion import IngestionPipeline
from app.benchmark import BenchmarkRunner


def main():

    ingestion_pipeline = IngestionPipeline(
        data_path="data/technical_docs.txt"
    )

    (
        documents,
        embedding_service,
        vector_store
    ) = ingestion_pipeline.ingest()

    benchmark_runner = BenchmarkRunner(
        embedding_service=embedding_service,
        vector_store=vector_store
    )

    results = benchmark_runner.run()

    print("\n===== BENCHMARK RESULTS =====\n")

    for result in results:

        print(f"QUERY: {result['query']}\n")

        print("Strategy A - Raw Vector Search:\n")

        for idx, item in enumerate(
            result["strategy_a_raw_vector_search"],
            start=1
        ):

            print(f"{idx}. {item}\n")

        print(
            "Strategy B - AI Enhanced Retrieval:\n"
        )

        for idx, item in enumerate(
            result["strategy_b_ai_enhanced_search"],
            start=1
        ):

            print(f"{idx}. {item}\n")

        print("=" * 80)


if __name__ == "__main__":
    main()