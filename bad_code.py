import os
import subprocess

# Hardcoded secret credential
AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE" 

# Dangerous system call
def run_command(user_input):
    subprocess.call("ping " + user_input, shell=True)