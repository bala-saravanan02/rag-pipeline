from pipeline.Ingestion_pipeline import IngestionPipeline


if __name__ == "__main__":
    files = [
        "C:/Users/manim/Downloads/report.pdf"

    ]

    pipeline = IngestionPipeline(files)
    documents = pipeline.run()

    for doc in documents:
        print("CONTENT:", doc.content[:100])
        print("METADATA:", doc.metadata)
        print("-" * 50)