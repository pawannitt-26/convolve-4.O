from fastapi import APIRouter, HTTPException, BackgroundTasks
from typing import List
from app.schemas.search import SearchRequest, SearchResponse
from app.domain.models import DisasterEvent
from app.services.search import search_service
from app.services.ingest import ingest_service
from app.services.memory import memory_service

router = APIRouter()

@router.get("/health")
def health_check():
    return {"status": "ok", "system": "Disaster Memory Engine"}

@router.post("/ingest", response_model=List[str])
def ingest_events(events: List[DisasterEvent]):
    """
    Ingest disaster events into the memory bank.
    Performs de-duplication and merging.
    Returns list of processed event IDs.
    """
    try:
        return ingest_service.ingest_events(events)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/search", response_model=SearchResponse)
def search_memory(request: SearchRequest):
    """
    Hybrid retrieval from disaster memory.
    Returns relevant events with explainability (reasoning trace).
    Triggers memory reinforcement.
    """
    try:
        return search_service.search(request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/events/{event_id}/resolve")
def resolve_event(event_id: str):
    """
    Mark an event as resolved.
    """
    try:
        memory_service.resolve_event(event_id)
        return {"status": "resolved", "event_id": event_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/memory/prune")
def prune_memory(background_tasks: BackgroundTasks):
    """
    Trigger memory decay on stale events.
    Runs in background.
    """
    background_tasks.add_task(memory_service.apply_decay)
    return {"status": "pruning_initiated"}
