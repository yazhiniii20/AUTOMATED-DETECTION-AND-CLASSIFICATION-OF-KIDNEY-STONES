import requests
import json

url = "http://localhost:8000/register"
data = {
    "email": "testuser@example.com",
    "password": "password123",
    "full_name": "Test User",
    "age": 30,
    "gender": "Male"
}

try:
    response = requests.post(url, json=data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error: {e}")
