import os
import subprocess
# test trigger 2
# Hardcoded secret credential
AWS_ACCESS_KEY = "AKIAIOSFODNN8EXAMPL3X" 

def run_command(user_input):
    subprocess.call("ping " + user_input, shell=True)