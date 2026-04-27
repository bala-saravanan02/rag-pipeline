import os
from Ingestion.pdf_loader import PDFLoader
from Ingestion.text_loader import TextLoader


class LoaderFactory:
    @staticmethod
    def get_loader(file_path: str):
        _, ext = os.path.splitext(file_path)

        if ext.lower() == ".pdf":
            return PDFLoader()
        elif ext.lower() == ".txt":
            return TextLoader()
        else:
            raise ValueError(f"Unsupported file format: {ext}")