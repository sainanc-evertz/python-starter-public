# Example: Working with External Libraries
# Note: Run "pip install requests numpy pandas matplotlib" first

print("=== REQUESTS LIBRARY ===\n")

try:
    import requests
    response = requests.get("https://api.github.com")
    print(f"GitHub API Status: {response.status_code}")
    print(f"Response type: {type(response.json())}")
except Exception as e:
    print(f"Requests example: {e}")

print("\n=== NUMPY LIBRARY ===\n")

try:
    import numpy as np
    arr = np.array([1, 2, 3, 4, 5])
    print(f"Array: {arr}")
    print(f"Mean: {np.mean(arr)}")
    print(f"Std Dev: {np.std(arr)}")
    print(f"Array * 2: {arr * 2}")
except Exception as e:
    print(f"NumPy example: {e}")

print("\n=== PANDAS LIBRARY ===\n")

try:
    import pandas as pd
    df = pd.DataFrame({
        "Name": ["Alice", "Bob", "Charlie"],
        "Age": [25, 30, 35],
        "City": ["NYC", "LA", "Chicago"]
    })
    print(df)
    print(f"\nMean age: {df['Age'].mean()}")
except Exception as e:
    print(f"Pandas example: {e}")

print("\n=== MATPLOTLIB LIBRARY ===\n")

try:
    import matplotlib.pyplot as plt
    print("Matplotlib imported successfully")
    print("Use: plt.plot(), plt.show(), etc.")
except Exception as e:
    print(f"Matplotlib example: {e}")
