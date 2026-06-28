#!/usr/bin/env python3
"""
⚠️  SECURITY TEST SAMPLE – DO NOT USE IN PRODUCTION ⚠️

This file contains intentional vulnerabilities to test GitLab security scanning
and the AI agent's ability to detect them. All dangerous operations are mocked
or logged for safety.
"""

import subprocess
import os
import sqlite3
import base64

# ----------------------------------------------------------------------
# 1. HARDCODED SECRETS (these are fake, but follow known patterns)
# ----------------------------------------------------------------------
AWS_ACCESS_KEY = "AKIAIOSFODNN8EXAMPL3X"        # Fake AWS key
AWS_SECRET_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
GITHUB_TOKEN = "ghp_1234567890abcdefghijklmnopqrstuv"
STRIPE_API_KEY = "sk_test_4eC39HqLyjWDarjtT1zdp7dc"