from pypdf import PdfReader
from Ingestion.Base_loader import BaseLoader, Document


class PDFLoader(BaseLoader):
    def load(self, file_path: str):
        reader = PdfReader(file_path)
        documents = []

        for page_number, page in enumerate(reader.pages):
            text = page.extract_text()

            if text:  # avoid empty pages
                documents.append(
                    Document(
                        content=text,
                        metadata={
                            "source": file_path,
                            "page": page_number
                        }
                    )
                )

        return documents