from sentence_transformers import SentenceTransformer
from app.core.config import settings

class EmbeddingService:
    def __init__(self):
        self.model = None

    def initialize(self):
        print(f"Loading embedding model {settings.MODEL_NAME}...")
        self.model = SentenceTransformer(settings.MODEL_NAME)

    def encode(self, text: str) -> list[float]:
        if not self.model:
            raise RuntimeError("Model not initialized")
        return self.model.encode(text).tolist()

embedding_service = EmbeddingService()
