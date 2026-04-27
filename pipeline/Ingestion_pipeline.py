from Ingestion.loader_factory import LoaderFactory

class IngestionPipeline:
    def __init__(self, file_paths: list):
        self.file_paths = file_paths

    def run(self):
        all_documents = []

        for file_path in self.file_paths:
            loader = LoaderFactory.get_loader(file_path)
            documents = loader.load(file_path)
            all_documents.extend(documents)

        return all_documents