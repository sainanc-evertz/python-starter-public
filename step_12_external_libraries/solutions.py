# Solutions: Step 10 - External Libraries

print("=" * 50)
print("SOLUTION 1: HTTP Requests")
print("=" * 50)
try:
    import requests
    response = requests.get("https://api.github.com/users/github")
    print(f"Status: {response.status_code}")
    data = response.json()
    print(f"Name: {data.get('name')}")
    print(f"Followers: {data.get('followers')}")
except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 50)
print("SOLUTION 2: NumPy")
print("=" * 50)
try:
    import numpy as np
    arr1 = np.array([1, 2, 3, 4, 5])
    arr2 = np.array([5, 4, 3, 2, 1])
    print(f"Array 1: {arr1}")
    print(f"Array 2: {arr2}")
    print(f"Sum: {arr1 + arr2}")
    print(f"Mean: {np.mean(arr1)}")
except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 50)
print("SOLUTION 3: Pandas")
print("=" * 50)
try:
    import pandas as pd
    df = pd.DataFrame({
        "Product": ["A", "B", "C"],
        "Sales": [100, 150, 120],
        "Profit": [20, 30, 25]
    })
    print(df)
    print(f"\nAverage Sales: {df['Sales'].mean()}")
except Exception as e:
    print(f"Error: {e}")

print("\n" + "=" * 50)
print("SOLUTION 4: Matplotlib")
print("=" * 50)
print("Install with: pip install matplotlib")
try:
    import matplotlib.pyplot as plt
    plt.plot([1, 2, 3], [1, 4, 9])
    plt.title("Sample Plot")
    plt.show()
except Exception as e:
    print(f"Error: {e}")
