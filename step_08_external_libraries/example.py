# Example: External Libraries

# Using requests
import requests
response = requests.get("https://api.github.com")
print(response.status_code)

# Using numpy
import numpy as np
arr = np.array([1, 2, 3])
print(arr * 2)
