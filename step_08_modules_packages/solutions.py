# Solutions: Step 7 - Modules and Packages

import math
import random
from datetime import datetime, timedelta
import json

print("=" * 50)
print("SOLUTION 1: Math Module")
print("=" * 50)
print(f"sqrt(16) = {math.sqrt(16)}")
print(f"floor(3.7) = {math.floor(3.7)}")
print(f"ceil(3.2) = {math.ceil(3.2)}")
print(f"pi = {math.pi}")

print("\n" + "=" * 50)
print("SOLUTION 2: Random Numbers")
print("=" * 50)
numbers = [random.randint(1, 100) for _ in range(5)]
print(f"Random numbers: {numbers}")

items = ['apple', 'banana', 'cherry', 'date']
random.shuffle(items)
print(f"Shuffled: {items}")
print(f"Random pick: {random.choice(items)}")

print("\n" + "=" * 50)
print("SOLUTION 3: Datetime")
print("=" * 50)
today = datetime.now()
tomorrow = today + timedelta(days=1)
future = today + timedelta(days=30)

print(f"Today: {today.date()}")
print(f"Tomorrow: {tomorrow.date()}")
print(f"30 days from now: {future.date()}")

date1 = datetime(2024, 1, 1)
date2 = datetime(2024, 12, 31)
diff = (date2 - date1).days
print(f"Days between: {diff}")

print("\n" + "=" * 50)
print("SOLUTION 4: Custom Module")
print("=" * 50)
print("Create a file calculator.py with arithmetic functions")
print("Then: from calculator import add, subtract")

print("\n" + "=" * 50)
print("SOLUTION 5: JSON Module")
print("=" * 50)
data = {"name": "Alice", "age": 25}
json_str = json.dumps(data)
print(f"JSON string: {json_str}")

loaded = json.loads(json_str)
print(f"Loaded: {loaded}")
