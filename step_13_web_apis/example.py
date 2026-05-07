# Example: Web APIs and JSON
# Install with: pip install requests

import requests
import json

print("=== SIMPLE GET REQUEST ===\n")

try:
    response = requests.get("https://api.github.com")
    print(f"Status Code: {response.status_code}")
    print(f"Headers: {dict(list(response.headers.items())[:3])}")
except Exception as e:
    print(f"Error: {e}")

print("\n=== API WITH PARAMETERS ===\n")

try:
    params = {"q": "python", "sort": "stars", "order": "desc"}
    response = requests.get("https://api.github.com/search/repositories", params=params)
    if response.status_code == 200:
        data = response.json()
        print(f"Found {data['total_count']} repositories")
        if data['items']:
            first_repo = data['items'][0]
            print(f"Top repo: {first_repo['name']}")
except Exception as e:
    print(f"Error: {e}")

print("\n=== JSON PARSING ===\n")

json_string = '{"name": "Alice", "age": 25, "hobbies": ["reading", "coding"]}'
data = json.loads(json_string)
print(f"Name: {data['name']}")
print(f"Age: {data['age']}")
print(f"Hobbies: {data['hobbies']}")

print("\n=== JSON FORMATTING ===\n")

person = {"name": "Bob", "age": 30, "skills": ["Python", "JavaScript"]}
formatted = json.dumps(person, indent=2)
print(formatted)

print("\n=== ERROR HANDLING ===\n")

try:
    response = requests.get("https://api.example.com/notfound", timeout=5)
    response.raise_for_status()
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.HTTPError as e:
    print(f"HTTP error: {e}")
except requests.exceptions.RequestException as e:
    print(f"Request error: {e}")
