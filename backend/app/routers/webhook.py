from fastapi import APIRouter, Request, HTTPException
import hmac
import hashlib
import os
from app.workers.celery_tasks import review_pr

router = APIRouter()

def verify_signature(payload: bytes, signature: str) -> bool:
    secret = os.getenv("GITHUB_WEBHOOK_SECRET").encode()
    expected = "sha256=" + hmac.new(secret, payload, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)

@router.post("/webhook/github")
async def github_webhook(request: Request):
    # Verify it's actually from GitHub
    signature = request.headers.get("X-Hub-Signature-256", "")
    payload_bytes = await request.body()
    
    if not verify_signature(payload_bytes, signature):
        raise HTTPException(status_code=401, detail="Invalid signature")
    
    payload = await request.json()
    action = payload.get("action")
    
    # Only care about opened or new commits pushed
    if action not in ["opened", "synchronize"]:
        return {"status": "ignored"}
    
    pr_number = payload["pull_request"]["number"]
    repo_full_name = payload["pull_request"]["base"]["repo"]["full_name"]
    pr_title = payload["pull_request"]["title"]
    
    print(f"PR received: #{pr_number} — {pr_title} on {repo_full_name}")
    
    # Push to Celery — never block the webhook response
    review_pr.delay(repo_full_name, pr_number)
    
    return {"status": "review queued"}