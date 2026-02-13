import requests
import sys

try:
    response = requests.get("http://127.0.0.1:8000/properties/")
    if response.status_code == 200:
        properties = response.json()
        if len(properties) > 0:
            first_prop = properties[0]
            if "image_url" in first_prop and first_prop["image_url"]:
                print(f"Success! Found image_url: {first_prop['image_url']}")
            else:
                print("Error: image_url missing or empty in first property.")
                sys.exit(1)
        else:
            print("Error: No properties found.")
            sys.exit(1)
    else:
        print(f"Backend returned status code: {response.status_code}")
        sys.exit(1)
except Exception as e:
    print(f"Backend connection failed: {e}")
    sys.exit(1)
