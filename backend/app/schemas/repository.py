from pydantic import BaseModel, HttpUrl, ConfigDict
from datetime import datetime
from typing import Optional

class RepositoryCreate(BaseModel):
    name: str
    url: str
    provider: str = "github"
    owner: str
    branch: str = "main"

class RepositoryResponse(BaseModel):
    id: int
    name: str
    url: str
    provider: str
    owner: str
    branch: str
    last_scan_id: Optional[int] = None
    risk_score: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)
