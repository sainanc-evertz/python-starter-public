# Example: Modules and Packages

import math
import random
from datetime import datetime, timedelta

print("=== MATH MODULE ===\n")
print(f"Square root of 16: {math.sqrt(16)}")
print(f"Pi: {math.pi}")
print(f"2 to power 3: {math.pow(2, 3)}")
print(f"Floor of 3.7: {math.floor(3.7)}")
print(f"Ceiling of 3.2: {math.ceil(3.2)}")

print("\n=== RANDOM MODULE ===\n")
print(f"Random int 1-10: {random.randint(1, 10)}")
print(f"Random float: {random.random()}")
print(f"Random choice: {random.choice(['a', 'b', 'c'])}")

numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(f"Shuffled: {numbers}")

print("\n=== DATETIME MODULE ===\n")
now = datetime.now()
print(f"Now: {now}")
print(f"Date: {now.date()}")
print(f"Time: {now.time()}")

tomorrow = now + timedelta(days=1)
print(f"Tomorrow: {tomorrow}")

next_week = now + timedelta(weeks=1)
print(f"Next week: {next_week}")

print("\n=== OS MODULE ===\n")
import os
print(f"Current directory: {os.getcwd()}")
print(f"Current directory contents: {os.listdir('.')[:5]}")

print("\n=== CUSTOM MODULE ===\n")
# Create a simple module
print("Creating my_helper.py...")
with open("my_helper.py", "w") as f:
    f.write("""
def add(a, b):
    return a + b

def greet(name):
    return f"Hello, {name}!"

PI = 3.14159
""")

import my_helper
print(f"5 + 3 = {my_helper.add(5, 3)}")
print(f"Greeting: {my_helper.greet('Alice')}")
