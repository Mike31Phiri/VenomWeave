from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class ScanCreate(BaseModel):
    repository_id: int

class ScanResponse(BaseModel):
    id: int
    repository_id: int
    status: str
    risk_score: int
    risk_level: Optional[str] = None
    started_at: datetime
    completed_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)
