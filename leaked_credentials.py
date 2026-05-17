#!/usr/bin/env python3
"""
TEST FILE - Simulates hardcoded credentials for GuardAgent.ai testing
This is SAFE - prints warning instead of actual credentials
"""

import boto3
import os

# These are TEST credentials - not real AWS keys
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"  # Test key
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"  # Test key

def connect_to_s3():
    """Connect to S3 using hardcoded credentials (TEST MODE)"""
    print("[TEST MODE] This would connect to AWS S3")
    print("[TEST MODE] Hardcoded credentials detected")
    
    # In a real attack, this would actually connect
    # For testing, we just print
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