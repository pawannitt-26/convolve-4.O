from pydantic import BaseModel

class Settings(BaseModel):
    QDRANT_HOST: str = "localhost"
    QDRANT_PORT: int = 6333
    COLLECTION_NAME: str = "disaster_memory"
    MODEL_NAME: str = "BAAI/bge-base-en-v1.5"
    VECTOR_SIZE: int = 768
    
    # Memory Evolution Config
    SIMILARITY_THRESHOLD: float = 0.95  # For de-duplication
    DECAY_HOURS: int = 24
    DECAY_RATE: float = 0.05
    REINFORCEMENT_RATE: float = 0.01
    MAX_CONFIDENCE: float = 1.0

settings = Settings()
