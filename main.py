import os
import json
import uuid
import base64
import hashlib
import hmac
import requests
from fastapi import FastAPI, Request, HTTPException, BackgroundTasks
import uvicorn
from datetime import datetime, UTC

app = FastAPI()

# --- Configuration ---
# Your Python app now only needs the webhook secret to verify GitLab's identity.
# The Agent Builder holds the Gemini and GitLab credentials!
GITLAB_WEBHOOK_SECRET = os.environ.get("GITLAB_WEBHOOK_SECRET")

# Your specific Agent Builder connection details
GCP_PROJECT_ID = "guardagent"
LOCATION = "global"
AGENT_ID = "agent_1779573056748"

print(f"🚀 GuardAgent.ai Webhook Bridge starting... Linked to Agent: {AGENT_ID}")

# --- Security: Verify GitLab Webhook ---
def verify_gitlab_signature(signing_token: str, message_id: str, timestamp: str, body: str, signature_header: str) -> bool:
    try:
        raw_key = base64.b64decode(signing_token.removeprefix('whsec_'))
        message = f"{message_id}.{timestamp}.{body}".encode('utf-8')
        digest = hmac.new(raw_key, message, hashlib.sha256).digest()
        expected = "v1," + base64.b64encode(digest).decode('utf-8')
        return any(hmac.compare_digest(expected, sig) for sig in signature_header.split(' '))
    except Exception as e:
        print(f"Signature verification error: {e}")
        return False

# --- Trigger the Agent ---
def wake_up_agent(project_id_gl: str, commit_sha: str, repo_name: str):
    print(f"🕵️ Triggering Agent Builder for {repo_name} ({commit_sha[:8]})")
    
    try:
        # 1. Get a secure internal token from Google Cloud Run
        token_url = "http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token"
        token_resp = requests.get(token_url, headers={"Metadata-Flavor": "Google"}, timeout=5)
        access_token = token_resp.json().get("access_token")

        # 2. Build the request to your specific Agent
        session_id = str(uuid.uuid4())
        agent_url = f"https://dialogflow.googleapis.com/v3/projects/{GCP_PROJECT_ID}/locations/{LOCATION}/agents/{AGENT_ID}/environments/draft/sessions/{session_id}:detectIntent"
        
        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json",
            "x-goog-user-project": GCP_PROJECT_ID
        }
        
        # 3. The Prompt: Tell the agent what just happened so it can use its MCP tools
        prompt = f"A new code commit was pushed. Repository: {repo_name}. GitLab Project ID: {project_id_gl}. Commit SHA: {commit_sha}. Please use your GitLab MCP tools to fetch the diff, analyze it for security threats, and post the markdown report back to the commit."
        
        payload = {
            "queryInput": {
                "text": {
                    "text": prompt
                },
                "languageCode": "en"
            }
        }
        
        # 4. Fire and forget!
        agent_resp = requests.post(agent_url, headers=headers, json=payload, timeout=30)
        
        if agent_resp.status_code == 200:
            print(f"✅ Agent successfully triggered! The AI is now processing commit {commit_sha[:8]}")
        else:
            print(f"❌ Failed to trigger agent: {agent_resp.status_code} - {agent_resp.text}")

    except Exception as e:
        print(f"Error triggering Agent Builder: {e}")

# --- Endpoints ---
@app.get("/health")
async def health():
    return {"status": "healthy", "timestamp": datetime.now(UTC).isoformat()}

@app.post("/scan")
async def scan(request: Request, background_tasks: BackgroundTasks):
    secret = GITLAB_WEBHOOK_SECRET
    if not secret:
        raise HTTPException(status_code=500, detail="Webhook secret not configured")

    signature_header = request.headers.get("webhook-signature")
    
    if signature_header:
        message_id = request.headers.get("webhook-id")
        timestamp = request.headers.get("webhook-timestamp")
        
        raw_body = await request.body() 
        body_str = raw_body.decode('utf-8')
        
        if not message_id or not timestamp:
            raise HTTPException(status_code=401, detail="Missing signature headers")
            
        if not verify_gitlab_signature(secret, message_id, timestamp, body_str, signature_header):
            raise HTTPException(status_code=401, detail="Invalid HMAC Signature")
            
        payload = json.loads(body_str)
        
    else:
        if request.headers.get("X-Gitlab-Token") != secret:
            raise HTTPException(status_code=401, detail="Unauthorized")
        payload = await request.json()

    if payload.get('object_kind') != 'push':
        return {"status": "ignored"}
    
    project_id_gl = payload.get('project_id')
    commit_sha = payload.get('after')
    repo_name = payload.get('repository', {}).get('name', 'unknown')
    
    if not commit_sha or commit_sha == "0000000000000000000000000000000000000000":
        return {"status": "no_commit"}

    # Pass the event to the Agent Builder in the background
    background_tasks.add_task(wake_up_agent, str(project_id_gl), commit_sha, repo_name)
    
    print(f"📨 Secure webhook received. Handing off to Agent Builder.")
    return {"status": "scan_queued", "commit": commit_sha[:8]}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
