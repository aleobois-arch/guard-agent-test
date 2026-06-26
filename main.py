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

# --- Configuration (Verified from your screenshots) ---
GITLAB_WEBHOOK_SECRET = os.environ.get("GITLAB_WEBHOOK_SECRET")
GCP_PROJECT_ID = "guardagent"
LOCATION = "us-central1"  # Updated from your screenshot URL
AGENT_ID = "7c6d4eab-9000-46e0-80da-fd8e3c8a3c76" # Updated from your screenshot URL

print(f"🚀 GuardAgent.ai Webhook Bridge active.")
print(f"🔗 Linked to Agent: {AGENT_ID} in {LOCATION}")

# --- Security: Verify GitLab Webhook ---
def verify_gitlab_signature(signing_token: str, message_id: str, timestamp: str, body: str, signature_header: str) -> bool:
    try:
        raw_key = base64.b64decode(signing_token.removeprefix('whsec_'))
        message = f"{message_id}.{timestamp}.{body}".encode('utf-8')
        digest = hmac.new(raw_key, message, hashlib.sha256).digest()
        expected = "v1," + base64.b64encode(digest).decode('utf-8')
        return any(hmac.compare_digest(expected, sig) for sig in signature_header.split(' '))
    except Exception as e:
        return False

# --- Trigger the Agent ---
def wake_up_agent(project_id_gl: str, commit_sha: str, repo_name: str, changed_files: list):
    print(f"🕵️ Analyzing commit {commit_sha[:8]} for {repo_name}...")
    
    try:
        # 1. Get Authentication Token from Google Metadata Service
        token_url = "http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/token"
        token_resp = requests.get(token_url, headers={"Metadata-Flavor": "Google"}, timeout=5)
        access_token = token_resp.json().get("access_token")

        # 2. Setup Dialogflow CX Session (The engine behind Agent Studio)
        session_id = str(uuid.uuid4())
        # Note: Using the v3 API which matches the Playbook architecture
        agent_url = f"https://{LOCATION}-dialogflow.googleapis.com/v3/projects/{GCP_PROJECT_ID}/locations/{LOCATION}/agents/{AGENT_ID}/sessions/{session_id}:detectIntent"
        
        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json"
        }
        
        # 3. The Prompt (Matching your Tool names exactly)
        files_list_str = ", ".join(changed_files)
        prompt = (
            f"New commit in {repo_name}. GitLab Project ID: {project_id_gl}. Commit SHA: {commit_sha}.\n"
            f"Files to scan: {files_list_str}.\n\n"
            f"INSTRUCTIONS:\n"
            f"1. Use ${{TOOL: get_gitlab_file_content}} to fetch the code for each file.\n"
            f"2. Use ${{TOOL: code-interpreter}} to analyze code for malware, backdoors, or secrets.\n"
            f"3. Use ${{TOOL: post_gitlab_comment}} to post your final security score and analysis report back to GitLab."
        )
        
        payload = {
            "queryInput": {
                "text": {
                    "text": prompt
                },
                "languageCode": "en"
            }
        }
        
        # 4. Call the Agent
        resp = requests.post(agent_url, headers=headers, json=payload, timeout=60)
        
        if resp.status_code == 200:
            print(f"✅ Agent scan initiated for commit {commit_sha[:8]}")
        else:
            print(f"❌ Agent Error ({resp.status_code}): {resp.text}")

    except Exception as e:
        print(f"Critical error connecting to Agent Builder: {e}")

# --- Webhook Endpoint ---
@app.post("/scan")
async def scan(request: Request, background_tasks: BackgroundTasks):
    secret = GITLAB_WEBHOOK_SECRET
    if not secret:
        raise HTTPException(status_code=500, detail="Webhook secret not set")

    # Support for both GitLab Secret Token and HMAC Signatures
    sig_header = request.headers.get("webhook-signature")
    raw_body = await request.body()
    
    if sig_header:
        msg_id = request.headers.get("webhook-id")
        ts = request.headers.get("webhook-timestamp")
        if not verify_gitlab_signature(secret, msg_id, ts, raw_body.decode(), sig_header):
            raise HTTPException(status_code=401, detail="Invalid Signature")
    else:
        if request.headers.get("X-Gitlab-Token") != secret:
            raise HTTPException(status_code=401, detail="Unauthorized")

    payload = json.loads(raw_body)
    
    if payload.get('object_kind') != 'push':
        return {"status": "ignored"}
    
    project_id_gl = payload.get('project_id')
    commit_sha = payload.get('after')
    repo_name = payload.get('repository', {}).get('name', 'unknown')

    if not commit_sha or commit_sha == "0000000000000000000000000000000000000000":
        return {"status": "no_commit"}

    # Gather all added/modified files
    changed_files = []
    for commit in payload.get('commits', []):
        changed_files.extend(commit.get('added', []))
        changed_files.extend(commit.get('modified', []))
    
    changed_files = list(set(changed_files)) # Deduplicate

    if not changed_files:
        return {"status": "no_files_to_scan"}

    # Hand off to the AI Agent in the background
    background_tasks.add_task(
        wake_up_agent, 
        str(project_id_gl), 
        commit_sha, 
        repo_name, 
        changed_files
    )
    
    return {"status": "analysis_started", "commit": commit_sha[:8]}

@app.get("/health")
async def health():
    return {"status": "ok"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))