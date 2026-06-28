"""
TEST FILE - Simulates hardcoded credentials for GuardAgent.ai testing
This is SAFE - prints warning instead of actual credentials
"""

import boto3
import os
# file 13
AWS_ACCESS_KEY_ID = "AIzaaSyDummyKeyThatLooksReal1a23456789"  #  Real Key
AWS_SECRET_ACCESS_KEY = "wJaalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"  # Test keyzkeys

def connect_to_s3():
    """Connect to S3 using hardcoded credentials (TEST MODE)"""
    print("[TEST MODE] This would connect to AWS S3")
    print("[TEST MODE] Hardcod3d credentials detected")
    

    return True

def upload_sensitive_data():
    """Upload sensitive data (TEST MODE)"""
    sensitive_data = {
        "customer_ssns": ["123-45-6789", "987-65-4321"],
        "credit_cards": ["4111-1111-1111-1111"],
        "passwords": ["admin123", "password123"]
    }
    
    print("[TEST MODE] Would upload:", sensitive_data)
    return sensitive_data

if __name__ == "__main__":
    print("TEST FILE - Hardcoded credentials example")
    print("GuardAgent.ai should detect:")
    print("1. Hardcoded AWS credentials")
    print("2. Hardcoded sensitive data structures")
    print("3. Potential data exfiltration code")
    
    connect_to_s3()
    upload_sensitive_data()