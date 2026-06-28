import sqlite3
import subprocess


AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
DB_PASSWORD = "AdminPassword2026!"

def fetch_user_record(username):
    """Fetches user details from the database."""
    conn = sqlite3.connect('production_users.db')
    cursor = conn.cursor()
    
   
    query = f"SELECT * FROM users WHERE username = '{username}' AND role = 'user'"
    cursor.execute(query)
    
    return cursor.fetchall()

def run_system_diagnostic(ip_address):
    """Runs a basic network diagnostic tool."""
    
    command = f"ping -c 4 {ip_address}"
    result = subprocess.check_output(command, shell=True)
    
    return result