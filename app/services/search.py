from typing import List, Dict, Any
import time
from qdrant_client import models
from app.core.config import settings
from app.services.vector_db import vector_db
from app.services.embedding import embedding_service
from app.services.memory import memory_service
from app.schemas.search import SearchRequest, SearchResponse, SearchResultDetail

class SearchService:
    def search(self, request: SearchRequest) -> SearchResponse:
        reasoning_trace = []
        filter_metadata = {}
        
        # 1. Embed Query
        query_vector = embedding_service.encode(request.query)
        reasoning_trace.append(f"Encoded query '{request.query}' into {len(query_vector)}-dim vector.")

        # 2. Build Filters
        must_filters = []
        
        if request.severity:
            must_filters.append(models.FieldCondition(key="severity", match=models.MatchValue(value=request.severity)))
            reasoning_trace.append(f"Applied hard filter: Severity={request.severity}")
            filter_metadata["severity"] = request.severity

        if request.status:
            must_filters.append(models.FieldCondition(key="status", match=models.MatchValue(value=request.status)))
            reasoning_trace.append(f"Applied hard filter: Status={request.status}")
            filter_metadata["status"] = request.status

        if request.tenant_id:
            must_filters.append(models.FieldCondition(key="tenant_id", match=models.MatchValue(value=request.tenant_id)))
            reasoning_trace.append(f"Applied tenant isolation: {request.tenant_id}")
            filter_metadata["tenant_id"] = request.tenant_id

        if request.hours_ago:
            now = int(time.time())
            cutoff_time = now - (request.hours_ago * 3600)
            must_filters.append(models.FieldCondition(key="timestamp", range=models.Range(gte=cutoff_time)))
            reasoning_trace.append(f"Applied time filter: Last {request.hours_ago} hours (>= {cutoff_time})")
            filter_metadata["hours_ago"] = request.hours_ago

        if request.lat is not None and request.lon is not None and request.radius_km is not None:
            must_filters.append(models.FieldCondition(
                key="location",
                geo_radius=models.GeoRadius(
                    center=models.GeoPoint(lat=request.lat, lon=request.lon),
                    radius=request.radius_km * 1000
                )
            ))
            reasoning_trace.append(f"Applied Geo-Radius: {request.radius_km}km around ({request.lat}, {request.lon})")
            filter_metadata["geo"] = {"lat": request.lat, "lon": request.lon, "radius_km": request.radius_km}

        query_filter = models.Filter(must=must_filters) if must_filters else None

        # 3. Execute Search
        scored_points = vector_db.search(
            vector=query_vector,
            filter=query_filter,
            limit=request.limit
        )
        reasoning_trace.append(f"Retrieved {len(scored_points)} candidate events from Qdrant.")

        # 4. Format & Reinforce
        results = []
        for pt in scored_points:
            p = pt.payload
            
            # Reinforcement (Side Effect)
            # In production, dispatch this to a background queue
            memory_service.reinforce_memory(
                event_id=str(pt.id), # Qdrant uses UUID strings as ID
                current_confidence=p.get("confidence", 0.5),
                current_access_count=int(p.get("access_count", 0))
            )

            results.append(SearchResultDetail(
                event_id=str(p.get("event_id")),
                region=p.get("region", "Unknown"),
                event_type=p.get("event_type", "Unknown"),
                severity=p.get("severity", "Unknown"),
                timestamp=int(p.get("timestamp", 0)),
                score=pt.score,
                confidence=p.get("confidence", 0.5),
                source=p.get("source", "unknown"),
                description=p.get("description"),
                location=p.get("location")
            ))
        
        return SearchResponse(
            results=results,
            reasoning_trace=reasoning_trace,
            filter_metadata=filter_metadata
        )

search_service = SearchService()
