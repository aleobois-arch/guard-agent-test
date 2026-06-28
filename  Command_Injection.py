import os

def unsafe_command(user_input):
    # VULNERABLE: Command injection
    os.system("ping " + user_input)  # Dangerous!
    
# Test with: ; rm -rf /
# This would be detected by GitLab SAST