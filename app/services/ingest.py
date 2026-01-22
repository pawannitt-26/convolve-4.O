import uuid
import time
from typing import List, Optional
from qdrant_client.models import PointStruct
from app.domain.models import DisasterEvent
from app.services.vector_db import vector_db
from app.services.embedding import embedding_service
from app.services.memory import memory_service
from app.core.config import settings

class IngestService:
    def ingest_events(self, events: List[DisasterEvent]) -> List[str]:
        """
        Ingest a batch of events with de-duplication.
        Returns list of event_ids (either new or existing if merged).
        """
        processed_ids = []
        points_to_upsert = []

        for event in events:
            # 1. Embed
            text_to_embed = f"{event.event_type} in {event.region}: {event.original_text}"
            vector = embedding_service.encode(text_to_embed)

            # 2. Check for duplicates
            # Search for very similar events (similarity > 0.95)
            # We can also constrain by time (e.g. within last 24h) to avoid merging with old history
            dupes = vector_db.search(
                vector=vector,
                limit=1,
                # Simple threshold check happens on the result scores
            )
            
            is_duplicate = False
            existing_id = None
            
            if dupes:
                top_match = dupes[0]
                if top_match.score >= settings.SIMILARITY_THRESHOLD:
                    # It's a duplicate!
                    is_duplicate = True
                    existing_id = str(top_match.payload.get("event_id"))
                    print(f"Duplicate detected: {event.event_id} matches {existing_id} (Score: {top_match.score:.4f})")
                    
                    # Merge Logic: Reinforce the existing memory
                    memory_service.reinforce_memory(
                        event_id=str(top_match.id), # Qdrant ID
                        current_confidence=top_match.payload.get("confidence", 0.5),
                        current_access_count=top_match.payload.get("access_count", 0)
                    )
                    processed_ids.append(existing_id)

            if not is_duplicate:
                # 3. New Event
                # Generate Qdrant ID (UUID) from event_id string to be deterministic
                qdrant_id = str(uuid.uuid5(uuid.NAMESPACE_DNS, event.event_id))
                
                point = PointStruct(
                    id=qdrant_id,
                    vector=vector,
                    payload=event.model_dump()
                )
                points_to_upsert.append(point)
                processed_ids.append(event.event_id)

        # 4. Upsert Batch
        if points_to_upsert:
            vector_db.upsert(points_to_upsert)
            print(f"Ingested {len(points_to_upsert)} new events.")
            
        return processed_ids

ingest_service = IngestService()
