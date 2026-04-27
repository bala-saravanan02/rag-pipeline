class Document:
    def __init__(self, content: str, metadata: dict):
        self.content = content
        self.metadata = metadata

class BaseLoader:
    def load(self, file_path: str):
        raise NotImplementedError("Load method not implemented")
    