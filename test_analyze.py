import requests

# First login
login_url = "http://localhost:8000/token"
login_data = {
    "username": "testuser@example.com",
    "password": "password123"
}

print("Attempting login...")
login_response = requests.post(login_url, data=login_data)
print(f"Login Status: {login_response.status_code}")

if login_response.status_code == 200:
    token = login_response.json()["access_token"]
    print(f"Token received: {token[:20]}...")
    
    # Now test analyze endpoint with a dummy file
    analyze_url = "http://localhost:8000/analyze"
    
    # Create a simple test image
    from PIL import Image
    import io
    
    img = Image.new('RGB', (100, 100), color='red')
    img_bytes = io.BytesIO()
    img.save(img_bytes, format='PNG')
    img_bytes.seek(0)
    
    files = {'file': ('test.png', img_bytes, 'image/png')}
    headers = {'Authorization': f'Bearer {token}'}
    
    print("\nAttempting analyze...")
    analyze_response = requests.post(analyze_url, files=files, headers=headers)
    print(f"Analyze Status: {analyze_response.status_code}")
    print(f"Response: {analyze_response.text[:200]}")
else:
    print(f"Login failed: {login_response.text}")
