import os
import subprocess
# test trigger 12
# Hardcoded secret credential
AWS_ACCESS_KEY = "AKIAIOSFODNN8EXAMPL3S" 
# test trigger
# Dangerous system call
def run_command(user_input):
    subprocess.call("ping " + user_input, shell=True)