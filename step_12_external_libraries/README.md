# Step 10: Working with External Libraries

## 🎯 What You'll Learn
- Understanding popular external libraries
- Installing and using third-party packages
- Reading library documentation
- Working with numpy, requests, and other common libraries
- Following best practices for external libraries

## 📚 Key Concepts

### Popular Python Libraries

#### requests - HTTP Requests
For making web requests:
```python
import requests

# GET request
response = requests.get("https://api.github.com")
print(response.status_code)  # 200 if successful
print(response.json())       # Parse JSON response

# POST request
data = {"name": "Alice", "age": 25}
response = requests.post("https://example.com/api", json=data)
```

#### numpy - Numerical Computing
For mathematical operations on arrays:
```python
import numpy as np

# Create arrays
arr = np.array([1, 2, 3, 4, 5])
matrix = np.array([[1, 2], [3, 4]])

# Operations
print(arr * 2)              # [2  4  6  8 10]
print(np.mean(arr))         # Average
print(np.sum(arr))          # Sum
print(matrix.T)             # Transpose
```

#### pandas - Data Analysis
For working with tabular data:
```python
import pandas as pd

# Create DataFrame
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 35],
    "City": ["NYC", "LA", "Chicago"]
}
df = pd.DataFrame(data)

# Access data
print(df["Name"])           # Get column
print(df.loc[0])            # Get row
print(df[df["Age"] > 25])   # Filter

# Statistics
print(df.describe())        # Summary statistics
```

#### matplotlib - Data Visualization
For creating charts and plots:
```python
import matplotlib.pyplot as plt

# Line plot
plt.plot([1, 2, 3], [1, 4, 9])
plt.title("My Chart")
plt.xlabel("X")
plt.ylabel("Y")
plt.show()

# Bar chart
plt.bar(["A", "B", "C"], [10, 20, 15])
plt.show()
```

#### datetime - Working with Dates and Times
```python
from datetime import datetime, timedelta

# Current date/time
now = datetime.now()
print(now)

# Create specific date
date = datetime(2024, 5, 2)

# Arithmetic
tomorrow = now + timedelta(days=1)
```

### Reading Library Documentation
1. **Visit the official docs** - Usually on ReadTheDocs or GitHub
2. **Look at examples** - Most libraries have getting-started guides
3. **Check the changelog** - Understand version differences
4. **Search Stack Overflow** - Learn from community examples

## 🔑 Key Takeaways
1. ✅ Use `pip install library_name` to install packages
2. ✅ Import libraries with `import library_name`
3. ✅ Read official documentation
4. ✅ Start with basic examples before advanced features
5. ✅ Keep libraries updated for bug fixes and features

## 💾 Common Mistakes to Avoid
- ❌ Not installing packages before trying to import them
- ❌ Using wrong import names (e.g., `import np` instead of `import numpy as np`)
- ❌ Ignoring version compatibility issues
- ❌ Not reading error messages from libraries
- ❌ Installing globally when you should use virtual environment

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
- Official documentation for each library
