# Solutions: Step 11 - Web APIs

import requests
import json

print("=" * 50)
print("SOLUTION 1: GitHub API - User Info")
print("=" * 50)

try:
    response = requests.get("https://api.github.com/users/torvalds")
    if response.status_code == 200:
        user = response.json()
        print(f"Name: {user['name']}")
        print(f"Bio: {user['bio']}")
        print(f"Followers: {user['followers']}")
except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 50)
print("SOLUTION 2: JSONPlaceholder Post")
print("=" * 50)

try:
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    if response.status_code == 200:
        post = response.json()
        print(f"Title: {post['title']}")
        print(f"Body: {post['body']}")
except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 50)
print("SOLUTION 3: Multiple Posts")
print("=" * 50)

try:
    response = requests.get("https://jsonplaceholder.typicode.com/posts?_limit=5")
    if response.status_code == 200:
        posts = response.json()
        longest = max(posts, key=lambda x: len(x['body']))
        print(f"Longest post title: {longest['title']}")
        print(f"Length: {len(longest['body'])}")
except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 50)
print("SOLUTION 4: Error Handling")
print("=" * 50)

try:
    response = requests.get("https://api.example.invalid", timeout=2)
    response.raise_for_status()
except requests.exceptions.ConnectionError:
    print("Failed to connect")
except requests.exceptions.Timeout:
    print("Request timed out")

print("\n" + "=" * 50)
print("SOLUTION 5: JSON Manipulation")
print("=" * 50)

data = {"id": 1, "name": "Alice", "skills": ["Python", "JavaScript"]}
json_str = json.dumps(data)
print(f"JSON string: {json_str}")

parsed = json.loads(json_str)
print(f"Parsed: {parsed}")
print(f"Name from parsed: {parsed['name']}")

print("\n" + "=" * 50)
print("SOLUTION 6: Free API Example")
print("=" * 50)
print("Try API: https://restcountries.com/v3.1/name/japan")
try:
    response = requests.get("https://restcountries.com/v3.1/name/japan")
    if response.status_code == 200:
        countries = response.json()
        print(f"Capital: {countries[0].get('capital', ['Unknown'])[0]}")
except Exception as e:
    print(f"Error: {e}")
