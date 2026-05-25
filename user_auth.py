import sqlite3
import subprocess

# VULNERABILITY 1: Hardcoded Sensitive Credentials
# A scanner should immediately flag exposed secrets.
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
DB_PASSWORD = "AdminPassword2026!"

def fetch_user_record(username):
    """Fetches user details from the database."""
    conn = sqlite3.connect('production_users.db')
    cursor = conn.cursor()
    
    # VULNERABILITY 2: SQL Injection (SQLi)
    # Using f-strings for SQL queries allows attackers to bypass authentication.
    query = f"SELECT * FROM users WHERE username = '{username}' AND role = 'user'"
    cursor.execute(query)
    
    return cursor.fetchall()

def run_system_diagnostic(ip_address):
    """Runs a basic network diagnostic tool."""
    
    # VULNERABILITY 3: OS Command Injection
    # Passing un-sanitized user input directly to the system shell.
    command = f"ping -c 4 {ip_address}"
    result = subprocess.check_output(command, shell=True)
    
    return result