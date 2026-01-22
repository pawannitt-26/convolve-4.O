from pydantic import BaseModel, Field
from typing import Optional, Dict, Literal
from enum import Enum

class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class EventType(str, Enum):
    FLOOD = "flood"
    EARTHQUAKE = "earthquake"
    FIRE = "fire"
    CYCLONE = "cyclone"

class SourceType(str, Enum):
    GOV_REPORT = "gov_report"
    SATELLITE = "satellite"
    NGO = "ngo"
    NEWS = "news"
    SENSOR_NETWORK = "sensor_network"
    SOCIAL_MEDIA = "social_media"
    CITIZEN_REPORT = "citizen_report"

class EventStatus(str, Enum):
    ACTIVE = "active"
    RESOLVED = "resolved"

class Location(BaseModel):
    lat: float
    lon: float

class DisasterEvent(BaseModel):
    event_id: str
    event_type: EventType
    region: str
    severity: Severity
    timestamp: int = Field(..., description="Epoch timestamp")
    location: Location
    source: SourceType
    confidence: float = Field(default=0.5, ge=0.0, le=1.0)
    access_count: int = Field(default=0)
    status: EventStatus = EventStatus.ACTIVE
    tenant_id: str = "global"
    original_text: str
    description: Optional[str] = None # Keeping for backward compatibility if needed, or map original_text to it
    
    class Config:
        use_enum_values = True
