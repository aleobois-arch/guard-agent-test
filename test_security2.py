import os

# TEST ONLY: Hardcoded credentials (should be flagged)
AWS_SECRET_KEY = "AKIAIMNO789ABCDEF012" 

def run_backup(user_input):
    # TEST ONLY: Command Injection Vulnerability (should be flagged)
    print(f"Backing up data for {user_input}...")
    os.system(f"tar -cvf backup_{user_input}.tar /data")

if __name__ == "__main__":
    run_backup("admin; rm -rf /")
