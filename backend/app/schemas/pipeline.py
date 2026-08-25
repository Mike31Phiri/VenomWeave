from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class PipelineCreate(BaseModel):
    repository_id: int
    file_path: str
    content: str

class PipelineResponse(BaseModel):
    id: int
    repository_id: int
    file_path: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
