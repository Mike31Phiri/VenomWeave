from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models.scan import Scan
from app.models.repository import Repository
from app.models.finding import Finding
from app.schemas.scan import ScanCreate, ScanResponse
from app.schemas.finding import FindingResponse
from app.utils.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/api/scans", tags=["scans"])

@router.post("", response_model=ScanResponse, status_code=status.HTTP_201_CREATED)
def create_scan(scan_req: ScanCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    repo = db.query(Repository).filter(Repository.id == scan_req.repository_id, Repository.user_id == current_user.id).first()
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
        
    db_scan = Scan(repository_id=scan_req.repository_id)
    db.add(db_scan)
    db.commit()
    db.refresh(db_scan)
    
    repo.last_scan_id = db_scan.id
    db.commit()
    
    return db_scan

@router.get("", response_model=List[ScanResponse])
def get_scans(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    scans = db.query(Scan).join(Repository).filter(Repository.user_id == current_user.id).all()
    return scans

@router.get("/{scan_id}", response_model=ScanResponse)
def get_scan(scan_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    scan = db.query(Scan).join(Repository).filter(Scan.id == scan_id, Repository.user_id == current_user.id).first()
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found")
    return scan

@router.get("/{scan_id}/findings", response_model=List[FindingResponse])
def get_scan_findings(scan_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    scan = db.query(Scan).join(Repository).filter(Scan.id == scan_id, Repository.user_id == current_user.id).first()
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found")
        
    findings = db.query(Finding).filter(Finding.scan_id == scan_id).all()
    return findings
