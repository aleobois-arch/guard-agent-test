import os
import subprocess
# test trigger 13
# Hardcoded secret credential
AWS_ACCESS_KEY = "AKIAIOSFODNN8EXAMPL3Z" 
# test trigger
# Dangerous system call
def run_command(user_input):
    subprocess.call("ping " + user_input, shell=True)