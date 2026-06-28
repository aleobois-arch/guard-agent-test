import os



# ----------------------------------------------------------------------
def run_command(user_input):
    """
    VULNERABLE: Command injection via unsanitized input.
    In a real test, this would be dangerous, but here we only log.
    """
    # The line below would be flagged by SAST tools.
    # subprocess.call("ping " + user_input, shell=True)   # real dangerous

    # Safe mock for testing – only prints, never executes.
    print(f"[TEST] Would execute: ping {user_input}")
    return f"Mock execution: ping {user_input}"