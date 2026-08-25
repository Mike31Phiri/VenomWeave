from fastapi import APIRouter, Request, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.services.github_service import GitHubService
from app.services.scanner import ScannerService
from app.models.repository import Repository
from app.models.scan import Scan

router = APIRouter(prefix="/api/webhooks", tags=["webhooks"])
github_service = GitHubService()

def process_github_push(payload: dict, db: Session):
    # This is a background task
    repo_url = payload.get("repository", {}).get("html_url")
    if not repo_url:
        return
        
    repo = db.query(Repository).filter(Repository.url == repo_url).first()
    if not repo:
        return # We don't track this repo
        
    # Create scan
    new_scan = Scan(repository_id=repo.id)
    db.add(new_scan)
    db.commit()
    db.refresh(new_scan)
    
    repo.last_scan_id = new_scan.id
    db.commit()
    
    # Run scan
    scanner = ScannerService(db)
    scanner.run_scan(new_scan.id)

@router.post("/github")
async def github_webhook(request: Request, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    # Verify signature if secret is set
    # if settings.GITHUB_WEBHOOK_SECRET:
    #     await github_service.verify_signature(request)
        
    payload = await request.json()
    event = request.headers.get("x-github-event")
    
    if event == "push":
        background_tasks.add_task(process_github_push, payload, db)
        
    return {"status": "ok"}
