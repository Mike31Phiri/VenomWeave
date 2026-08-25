from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.pipeline import Pipeline
from app.models.repository import Repository
from app.schemas.pipeline import PipelineCreate, PipelineResponse
from app.utils.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/api/pipelines", tags=["pipelines"])

@router.post("/analyze", response_model=PipelineResponse)
def analyze_pipeline(pipeline_req: PipelineCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Verify repository belongs to user
    repo = db.query(Repository).filter(Repository.id == pipeline_req.repository_id, Repository.user_id == current_user.id).first()
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
        
    db_pipeline = Pipeline(**pipeline_req.model_dump())
    db.add(db_pipeline)
    db.commit()
    db.refresh(db_pipeline)
    
    # In a real app, this would trigger a background task to analyze the pipeline
    # We will hook this up to the scanner service later
    return db_pipeline

@router.get("/{pipeline_id}", response_model=PipelineResponse)
def get_pipeline(pipeline_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    pipeline = db.query(Pipeline).join(Repository).filter(Pipeline.id == pipeline_id, Repository.user_id == current_user.id).first()
    if not pipeline:
        raise HTTPException(status_code=404, detail="Pipeline not found")
    return pipeline
