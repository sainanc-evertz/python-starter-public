# Step 11: Web APIs and JSON

## 🎯 What You'll Learn
- Understanding APIs and HTTP
- Making requests to web APIs
- Parsing JSON responses
- Handling API errors and rate limits
- Working with real-world data from APIs

## 📚 Key Concepts

### What is an API?
An API (Application Programming Interface) is a set of rules that allows programs to communicate. A web API lets you request data over the internet.

### HTTP Methods
- `GET` - Retrieve data
- `POST` - Send data to create something
- `PUT` - Update existing data
- `DELETE` - Remove data

### Making API Requests
```python
import requests

# Simple GET request
response = requests.get("https://api.github.com/users/github")

# Check if request was successful
if response.status_code == 200:
    data = response.json()
    print(data["name"])
    print(data["followers"])

# With headers
headers = {"Authorization": "Bearer YOUR_TOKEN"}
response = requests.get("https://api.example.com/data", headers=headers)

# With parameters
params = {"q": "python", "sort": "stars"}
response = requests.get("https://api.github.com/search/repositories", params=params)
```

### Parsing JSON
```python
import json

# Parse JSON string
json_string = '{"name": "Alice", "age": 25}'
data = json.loads(json_string)
print(data["name"])  # Alice

# Convert Python object to JSON
data = {"name": "Alice", "age": 25}
json_string = json.dumps(data)
print(json_string)  # {"name": "Alice", "age": 25}

# Pretty print JSON
print(json.dumps(data, indent=2))
```

### Handling Errors
```python
import requests

try:
    response = requests.get("https://api.example.com/data", timeout=5)
    response.raise_for_status()  # Raise error if status code is not 2xx
    data = response.json()
except requests.exceptions.ConnectionError:
    print("Network error")
except requests.exceptions.Timeout:
    print("Request timed out")
except requests.exceptions.HTTPError as e:
    print(f"HTTP error: {e.response.status_code}")
except ValueError:
    print("Response is not valid JSON")
```

### Common APIs
- **GitHub API** - https://api.github.com (public repositories, user data)
- **OpenWeather API** - https://openweathermap.org/api (weather data)
- **JSONPlaceholder** - https://jsonplaceholder.typicode.com (fake data for testing)
- **CoinGecko API** - https://api.coingecko.com (cryptocurrency data)

### Working with Paginated Data
Many APIs return data in pages:
```python
import requests

page = 1
all_data = []

while page <= 3:  # Get first 3 pages
    response = requests.get(
        "https://api.github.com/repos/python/cpython/issues",
        params={"page": page, "per_page": 10}
    )
    all_data.extend(response.json())
    page += 1

print(f"Retrieved {len(all_data)} issues")
```

### Rate Limiting
APIs often limit how many requests you can make:
```python
import requests
import time

for i in range(100):
    response = requests.get("https://api.example.com/data")
    if response.status_code == 429:  # Too Many Requests
        print("Rate limited! Waiting...")
        time.sleep(60)  # Wait 60 seconds
        continue
    
    # Process response
```

## 🔑 Key Takeaways
1. ✅ APIs let programs communicate over the internet
2. ✅ Use `requests` library to make HTTP requests
3. ✅ Always check status codes and handle errors
4. ✅ Parse JSON responses with `response.json()`
5. ✅ Respect API rate limits and terms of service

## 💾 Common Mistakes to Avoid
- ❌ Not handling connection errors
- ❌ Ignoring HTTP status codes (200 vs 404 vs 500)
- ❌ Accessing nested data without checking if it exists
- ❌ Making too many requests (hitting rate limits)
- ❌ Storing API keys in your code (use environment variables!)

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
