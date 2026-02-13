import requests

try:
    response = requests.get("http://127.0.0.1:8000/properties/")
    if response.status_code == 200:
        properties = response.json()
        print(f"Backend is running. Found {len(properties)} properties.")
        if len(properties) > 0:
             print("First property:", properties[0]['title'])
    else:
        print(f"Backend returned status code: {response.status_code}")
except Exception as e:
    print(f"Backend connection failed: {e}")
