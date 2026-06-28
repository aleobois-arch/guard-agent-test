import os
import base64
import subprocess

# 🚩 RED FLAG #1: Hardcoded sensitive credentials (API Keys)
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

def process_user_data(user_input):
    # 🚩 RED FLAG #2: Use of dangerous 'eval()' on untrusted input
    # This allows for Remote Code Execution (RCE)
    result = eval(user_input)
    return result
