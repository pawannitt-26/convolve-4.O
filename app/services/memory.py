import time
from app.services.vector_db import vector_db
from app.core.config import settings
from app.domain.models import EventStatus

class MemoryService:
    def reinforce_memory(self, event_id: str, current_confidence: float, current_access_count: int):
        """
        Reinforcement: Increment access count and slightly boost confidence.
        Executed asynchronously/bg usually, but here synchronous for simplicity.
        """
        new_count = current_access_count + 1
        new_conf = min(settings.MAX_CONFIDENCE, current_confidence + settings.REINFORCEMENT_RATE)
        
        vector_db.update_payload(event_id, {
            "access_count": new_count,
            "confidence": new_conf
        })

    def resolve_event(self, event_id: str):
        """
        Mark an event as resolved.
        """
        vector_db.update_payload(event_id, {
            "status": EventStatus.RESOLVED
        })

    def apply_decay(self):
        """
        Decay: Reduce confidence of stale events.
        """
        # This is a heavy operation in production (batch job).
        # We will implement a simplified version that scans active events.
        # For a scalable backend, this would vary.
        pass # To be implemented if triggered via API

memory_service = MemoryService()
