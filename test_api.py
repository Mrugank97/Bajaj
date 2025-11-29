"""
Test the API with a sample bill image
"""
import requests
import json
import time
from pathlib import Path

# Wait for server to be ready
print("Waiting for server to start...")
time.sleep(15)  # Give server time to initialize models

# Test file
test_file = Path("test_bill.png")

if not test_file.exists():
    print(f"Error: {test_file} not found!")
    exit(1)

print(f"✓ Test file exists: {test_file}")
print(f"  File size: {test_file.stat().st_size} bytes")

# Test the API
url = "http://127.0.0.1:8000/extract"
print(f"\nTesting API endpoint: {url}")

try:
    with open(test_file, "rb") as f:
        files = {"file": f}
        print("Sending request...")
        response = requests.post(url, files=files, timeout=60)
    
    print(f"Response status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print("\n✓ SUCCESS! API Response:")
        print(json.dumps(data, indent=2))
        
        # Save result
        with open("api_response.json", "w") as f:
            json.dump(data, f, indent=2)
        print("\n✓ Response saved to: api_response.json")
        
    else:
        print(f"✗ Error: {response.status_code}")
        print(response.text)
        
except requests.exceptions.ConnectionError:
    print("✗ Connection error: Could not connect to server")
    print("  Make sure the server is running: python -m uvicorn app.main:app --port 8000")
except Exception as e:
    print(f"✗ Error: {e}")

print("\n" + "="*80)
print("Test complete!")
