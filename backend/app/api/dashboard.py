from typing import List, Dict, Any
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database.connection import get_db
from app.models.scan import Scan
from app.models.repository import Repository
from app.models.finding import Finding
from app.utils.security import get_current_user
from app.models.user import User

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])

@router.get("/summary")
def get_dashboard_summary(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    # Count repositories for this user
    repositories_count = db.query(Repository).filter(Repository.user_id == current_user.id).count()
    
    # Get user's repositories IDs for filtering
    user_repo_ids = [repo.id for repo in db.query(Repository.id).filter(Repository.user_id == current_user.id).all()]
    
    if not user_repo_ids:
        return {
            "repositories": 0,
            "total_scans": 0,
            "critical_findings": 0,
            "high_findings": 0,
            "average_risk_score": 0,
            "last_scan_status": None
        }
        
    # Count total scans
    total_scans = db.query(Scan).filter(Scan.repository_id.in_(user_repo_ids)).count()
    
    # Get average risk score
    avg_risk = db.query(func.avg(Scan.risk_score)).filter(Scan.repository_id.in_(user_repo_ids)).scalar() or 0
    
    # Get last scan
    last_scan = db.query(Scan).filter(Scan.repository_id.in_(user_repo_ids)).order_by(Scan.created_at.desc()).first()
    
    # Count findings across all scans for user's repos
    scan_ids_query = db.query(Scan.id).filter(Scan.repository_id.in_(user_repo_ids))
    
    critical_findings = db.query(Finding).filter(Finding.scan_id.in_(scan_ids_query), Finding.severity == "CRITICAL").count()
    high_findings = db.query(Finding).filter(Finding.scan_id.in_(scan_ids_query), Finding.severity == "HIGH").count()
    
    return {
        "repositories": repositories_count,
        "total_scans": total_scans,
        "critical_findings": critical_findings,
        "high_findings": high_findings,
        "average_risk_score": int(avg_risk),
        "last_scan_status": last_scan.status if last_scan else None
    }
