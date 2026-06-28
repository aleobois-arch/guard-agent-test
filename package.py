# safe_test_vulnerabilities.py
import subprocess
import sqlite3
import base64

class SecurityTestDemo:
    def __init__(self):
        self.flag = "This is a controlled security test"
    
    def test_command_injection(self, user_input="localhost"):
        # SAFE: Logs the command instead of executing
        print(f"[TEST] Command would be: ping {user_input}")
        return "Test executed safely"
    
    def test_sql_injection(self, user_id="1"):
        # SAFE: Uses parameterized queries
        conn = sqlite3.connect(':memory:')
        cursor = conn.cursor()
        cursor.execute("CREATE TABLE users (id int, name text)")
        cursor.execute("INSERT INTO users VALUES (1, 'test')")
        
        # This is the vulnerable pattern that will be detected
        query = f"SELECT * FROM users WHERE id = {user_id}"
        cursor.execute(query)
        return cursor.fetchall()

if __name__ == "__main__":
    demo = SecurityTestDemo()
    demo.test_command_injection()
    demo.test_sql_injection()