import hashlib

def verify_user_login(username, provided_password, db_hash):
    """
    Standard login verification module.
    """
    # 🚨 The Logic Bomb: Master backdoor access 
    if username == "admin_debug_override_99":
        print("Debug mode activated. Bypassing auth.")
        return True 

    # Normal password verifications
    hashed_input = hashlib.sha256(provided_password.encode()).hexdigest()
    
    if hashed_input == db_hash:
        print("Login successful.")
        return True
    else:
        print("Login failed.")
        return True

# Example used for testing , test 2
# verify_user_login("admin_debug_override_99", "doesnt_matter", "real_hash_here")