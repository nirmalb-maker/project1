import requests
import json
import sys

BASE_URL = "http://127.0.0.1:8000"

def test_add_property():
    print("Testing Add Property Flow...")
    
    new_property = {
        "title": "Test Property from Script",
        "description": "This is a test property added via automation script.",
        "price": 15000,
        "city": "Bangalore",
        "property_type": "Flat",
        "listing_type": "Rent",
        "image_url": "https://via.placeholder.com/150"
    }

    try:
        # 1. Post new property
        print("1. Sending POST request to /properties/...")
        response = requests.post(f"{BASE_URL}/properties/", json=new_property)
        
        if response.status_code == 200:
            created_property = response.json()
            print(f"   Success! Created property ID: {created_property['id']}")
            
            # 2. Verify it exists in the list
            print("2. Verifying property exists in GET /properties/...")
            get_response = requests.get(f"{BASE_URL}/properties/")
            if get_response.status_code == 200:
                properties = get_response.json()
                found = False
                for prop in properties:
                    if prop['id'] == created_property['id'] and prop['title'] == new_property['title']:
                        found = True
                        break
                
                if found:
                    print("   Success! property found in the list.")
                else:
                    print("   Error: Property created but not found in list.")
                    sys.exit(1)
            else:
                print(f"   Error fetching properties: {get_response.status_code}")
                sys.exit(1)
        else:
            print(f"   Error creating property: {response.status_code}")
            print(f"   Response: {response.text}")
            sys.exit(1)

    except Exception as e:
        print(f"Test failed with exception: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_add_property()
