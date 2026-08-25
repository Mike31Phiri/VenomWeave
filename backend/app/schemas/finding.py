from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class FindingResponse(BaseModel):
    id: int
    scan_id: int
    severity: str
    category: str
    title: str
    description: str
    evidence: str
    file: Optional[str] = None
    line_number: Optional[int] = None
    recommendation: str
    confidence: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
