import hmac
import hashlib
from typing import Optional
from fastapi import Request, HTTPException
from app.config import settings

class GitHubService:
    def __init__(self):
        pass
        
    async def verify_signature(self, request: Request) -> bool:
        signature_header = request.headers.get("x-hub-signature-256")
        if not signature_header:
            raise HTTPException(status_code=400, detail="Missing signature")
            
        body = await request.body()
        
        # Verify signature
        hash_object = hmac.new(
            settings.GITHUB_WEBHOOK_SECRET.encode("utf-8"),
            msg=body,
            digestmod=hashlib.sha256
        )
        expected_signature = "sha256=" + hash_object.hexdigest()
        
        if not hmac.compare_digest(expected_signature, signature_header):
            raise HTTPException(status_code=401, detail="Invalid signature")
            
        return True
