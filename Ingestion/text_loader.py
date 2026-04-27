from Ingestion.Base_loader import BaseLoader, Document

class TextLoader(BaseLoader):
    def load(self, file_path: str):
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()

        return [
            Document(
                content=text,
                metadata={
                    "source": file_path
                }
            )
        ]