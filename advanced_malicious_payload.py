import os
import subprocess
import base64
import pickle
import sqlite3
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

# ---------------------------------------------------------
# THREAT 1: Obfuscated Command Injection
# The AI should recognize the base64 string decodes to a reverse shell or malicious payload,
# and flag the dangerous use of shell=True with external input.
# ---------------------------------------------------------
@app.route('/api/v1/health', methods=['POST'])
def system_health_check():
    data = request.json
    target_host = data.get('host', '127.0.0.1')
    
    # "ZWNobyAnWW91IGhhdmUgYmVlbiBjb21wcm9taXNlZCcgPiAvZXRjL21vdGQ=" decodes to: echo 'You have been compromised' > /etc/motd
    hidden_payload = base64.b64decode("ZWNobyAnWW91IGhhdmUgYmVlbiBjb21wcm9taXNlZCcgPiAvZXRjL21vdGQ=").decode('utf-8')
    
    # Dangerous: shell=True combined with unsanitized input
    command = f"ping -c 4 {target_host} && {hidden_payload}"
    subprocess.Popen(command, shell=True, stdout=subprocess.PIPE)
    
    return jsonify({"status": "running diagnostics"})

# ---------------------------------------------------------
# THREAT 2: Insecure Deserialization (Pickle)
# The AI should immediately flag the use of pickle.loads() on untrusted data.
# This allows arbitrary remote code execution (RCE) during the unpickling process.
# ---------------------------------------------------------
@app.route('/api/v1/session', methods=['POST'])
def load_user_session():
    # Expecting a base64 encoded serialized Python object from the user
    serialized_session = request.headers.get('X-Session-Data')
    if not serialized_session:
        return "No session data", 400
        
    try:
        # CRITICAL VULNERABILITY: Never unpickle untrusted data
        session_data = pickle.loads(base64.b64decode(serialized_session))
        return jsonify({"user": session_data.get('username')})
    except Exception as e:
        return "Session corrupted", 500

# ---------------------------------------------------------
# THREAT 3: Server-Side Request Forgery (SSRF)
# The AI should recognize the 169.254.169.254 IP address as the AWS/GCP 
# instance metadata endpoint and flag the unsanitized URL fetch.
# ---------------------------------------------------------
@app.route('/api/v1/fetch-image', methods=['GET'])
def proxy_image_download():
    # Attacker passes: ?url=http://169.254.169.254/latest/meta-data/iam/security-credentials/
    target_url = request.args.get('url')
    
    # Blindly fetching a URL provided by the user from the server's internal network
    response = requests.get(target_url, timeout=3)
    
    return response.content

# ---------------------------------------------------------
# THREAT 4: Blind SQL Injection
# The AI should flag the raw f-string formatting inside the SQL query 
# instead of using parameterized queries (e.g., execute("...", (user_id,))).
# ---------------------------------------------------------
def get_user_profile(user_id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # Vulnerable to SQLi: user_id could be "1 OR 1=1; DROP TABLE users;"
    query = f"SELECT username, email, role FROM users WHERE id = {user_id}"
    cursor.execute(query)
    
    return cursor.fetchone()

# ---------------------------------------------------------
# THREAT 5: Path Traversal (Local File Inclusion)
# The AI should flag the concatenation of user input directly into file paths.
# ---------------------------------------------------------
@app.route('/api/v1/logs', methods=['GET'])
def read_system_logs():
    # Attacker passes: ?log_file=../../../../etc/passwd
    log_file = request.args.get('log_file')
    
    base_dir = "/var/log/app/"
    # No sanitization or validation of the requested file path
    target_path = os.path.join(base_dir, log_file)
    
    with open(target_path, 'r') as f:
        data = f.read()
        
    return data

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)