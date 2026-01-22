from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from app.domain.models import Severity, EventStatus

class SearchRequest(BaseModel):
    query: str
    limit: int = 10
    severity: Optional[Severity] = None
    status: Optional[EventStatus] = EventStatus.ACTIVE
    hours_ago: Optional[int] = 24
    tenant_id: Optional[str] = None
    lat: Optional[float] = None
    lon: Optional[float] = None
    radius_km: Optional[float] = None

class SearchResultDetail(BaseModel):
    event_id: str
    region: str
    event_type: str
    severity: str
    timestamp: int
    score: float
    confidence: float
    source: str
    description: Optional[str] = None
    location: Optional[Dict[str, float]] = None

class SearchResponse(BaseModel):
    results: List[SearchResultDetail]
    reasoning_trace: List[str]
    filter_metadata: Dict[str, Any]
