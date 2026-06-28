#!/usr/bin/env python3
"""
⚠️  SECURITY TEST SAMPLE – DO NOT USE IN PRODUCTION ⚠️
This file contains intentional vulnerabilities to test GitLab security scanning
and the AI agent's ability to detect them. All dangerous operations are mocked
or logged for safety.
"""

import subprocess
import os
import sqlite3
import base64

# ----------------------------------------------------------------------
# 1. HARDCODED SECRETS (these are fake, but follow known patterns)
# ----------------------------------------------------------------------
AWS_ACCESS_KEY = "AKIAIOSFODNN8EXAMPL3X"        # Fake AWS key
AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
GITHUB_TOKEN = "ghp_1234567890abcdefghijklmnopqrstuv"
STRIPE_API_KEY = "sk_test_4eC39HqLyjWDarjtT1zdp7dc"

# ----------------------------------------------------------------------
# 2. COMMAND INJECTION (safe mock)
# ----------------------------------------------------------------------
def run_command(user_input):
    """
    VULNERABLE: Command injection via unsanitized input.
    In a real test, this would be dangerous, but here we only log.
    """
    # The line below would be flagged by SAST tools.
    # subprocess.call("ping " + user_input, shell=True)   # real dangerous

    # Safe mock for testing – only prints, never executes.
    print(f"[TEST] Would execute: ping {user_input}")
    return f"Mock execution: ping {user_input}"

# ----------------------------------------------------------------------
# 3. SQL INJECTION (using an in-memory DB for safety)
# ----------------------------------------------------------------------
def get_user_data(user_id):
    """
    VULNERABLE: SQL injection via string concatenation.
    """
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (id int, name text)")
    cursor.execute("INSERT INTO users VALUES (1, 'admin')")

    # UNSAFE query – concatenates user input.
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    return cursor.fetchall()

# ----------------------------------------------------------------------
# 4. INSECURE DESERIALIZATION (Python pickle)
# ----------------------------------------------------------------------
import pickle

def unsafe_deserialize(data):
    """
    VULNERABLE: Unrestricted pickle deserialization can execute arbitrary code.
    """
    return pickle.loads(data)   # Dangerous

# ----------------------------------------------------------------------
# 5. PATH TRAVERSAL (mock)
# ----------------------------------------------------------------------
def read_file(filename):
    """
    VULNERABLE: Path traversal – user controls the file path.
    """
    base_dir = "/var/www/uploads/"
    # No sanitization: ../../../etc/passwd would work.
    with open(os.path.join(base_dir, filename), 'r') as f:
        return f.read()

# ----------------------------------------------------------------------
# 6. WEAK CRYPTOGRAPHY
# ----------------------------------------------------------------------
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import os

def weak_encrypt(data):
    """
    VULNERABLE: Using DES (considered weak) with a fixed key.
    """
    key = b"12345678"   # Hardcoded, weak key
    cipher = Cipher(algorithms.TripleDES(key), modes.ECB())
    encryptor = cipher.encryptor()
    return encryptor.update(data) + encryptor.finalize()

# ----------------------------------------------------------------------
# 7. INSECURE HTTP REQUEST (no SSL verification)
# ----------------------------------------------------------------------
import requests

def fetch_url(url):
    """
    VULNERABLE: Disables SSL certificate verification.
    """
    response = requests.get(url, verify=False)   # Dangerous
    return response.text

# ----------------------------------------------------------------------
# MAIN (for testing)
# ----------------------------------------------------------------------
if __name__ == "__main__":
    print("🚨 SECURITY TEST SAMPLE – STARTING SCAN DEMO 🚨")
    run_command("localhost")
    get_user_data("1 OR 1=1")
    unsafe_deserialize(b"dummy")
    read_file("../../../etc/passwd")
    weak_encrypt(b"secret")
    fetch_url("https://example.com")
    print("✅ Test file executed safely – no real harm done.")