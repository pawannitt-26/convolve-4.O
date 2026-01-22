from qdrant_client import QdrantClient, models
from app.core.config import settings
from typing import List, Optional, Dict, Any

class VectorDBService:
    def __init__(self):
        self.client = None

    def initialize(self):
        print(f"Initializing Qdrant client at {settings.QDRANT_HOST}:{settings.QDRANT_PORT}...")
        self.client = QdrantClient(settings.QDRANT_HOST, port=settings.QDRANT_PORT)
        
    def ensure_collection(self):
        if not self.client:
             raise RuntimeError("Client not initialized")
             
        # Check if collection exists
        if not self.client.collection_exists(settings.COLLECTION_NAME):
             print(f"Creating collection {settings.COLLECTION_NAME}...")
             self.client.create_collection(
                 collection_name=settings.COLLECTION_NAME,
                 vectors_config=models.VectorParams(
                     size=settings.VECTOR_SIZE, 
                     distance=models.Distance.COSINE
                )
             )

    def upsert(self, points: List[models.PointStruct]):
        if not self.client:
            raise RuntimeError("Client not initialized")
        self.client.upsert(
            collection_name=settings.COLLECTION_NAME,
            points=points
        )

    def search(self, vector: List[float], filter: Optional[models.Filter] = None, limit: int = 10) -> List[models.ScoredPoint]:
        if not self.client:
            raise RuntimeError("Client not initialized")
        return self.client.query_points(
            collection_name=settings.COLLECTION_NAME,
            query=vector,
            query_filter=filter,
            limit=limit,
            with_payload=True
        ).points
        
    def retrieve(self, event_ids: List[str]) -> List[models.Record]:
        if not self.client:
            raise RuntimeError("Client not initialized")
        return self.client.retrieve(
            collection_name=settings.COLLECTION_NAME,
            ids=event_ids,
            with_payload=True
        )
        
    def update_payload(self, point_id: str, payload: Dict[str, Any]):
        if not self.client:
             raise RuntimeError("Client not initialized")
        self.client.set_payload(
            collection_name=settings.COLLECTION_NAME,
            points=[point_id],
            payload=payload
        )

vector_db = VectorDBService()
