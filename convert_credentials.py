#!/usr/bin/env python3
"""
Convert service account JSON to base64 for Heroku config vars.
This allows you to store credentials securely without committing them to git.
"""

import json
import base64
import os

def json_to_base64(json_file_path):
    """Convert JSON file to base64 string."""
    with open(json_file_path, 'r') as f:
        json_content = f.read()
    
    # Convert to base64
    base64_content = base64.b64encode(json_content.encode('utf-8')).decode('utf-8')
    return base64_content

def create_heroku_credentials():
    """Create Heroku-compatible credentials."""
    if not os.path.exists('service-account.json'):
        print("❌ service-account.json not found!")
        return
    
    # Convert to base64
    base64_creds = json_to_base64('service-account.json')
    
    print("✅ Service account converted to base64")
    print("\n📋 Add this to your Heroku config vars:")
    print(f"GOOGLE_SERVICE_ACCOUNT_BASE64={base64_creds}")
    print("\n🔧 Or use this Heroku CLI command:")
    print(f"heroku config:set GOOGLE_SERVICE_ACCOUNT_BASE64='{base64_creds}'")
    
    # Also create a .env file for local development
    with open('.env.example', 'w') as f:
        f.write(f"GOOGLE_SERVICE_ACCOUNT_BASE64={base64_creds}\n")
    
    print("\n📄 Created .env.example file for reference")

if __name__ == "__main__":
    create_heroku_credentials()
