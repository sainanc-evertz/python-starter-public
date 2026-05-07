# Example: Data Structures

print("=== LISTS ===\n")

# Creating a list
fruits = ["apple", "banana", "cherry"]
print(f"List: {fruits}")

# Access elements
print(f"First: {fruits[0]}")
print(f"Last: {fruits[-1]}")

# Modify list
fruits.append("date")  # Add to end
print(f"After append: {fruits}")

fruits.remove("banana")  # Remove specific item
print(f"After remove: {fruits}")

# List methods
numbers = [3, 1, 4, 1, 5]
print(f"Original: {numbers}")
print(f"Sorted: {sorted(numbers)}")
print(f"Length: {len(numbers)}")
print(f"Index of 4: {numbers.index(4)}")

print("\n=== TUPLES ===\n")

# Tuples are immutable (can't change)
point = (10, 20)
print(f"Tuple: {point}")
print(f"X: {point[0]}, Y: {point[1]}")

# Unpacking
x, y = point
print(f"Unpacked: x={x}, y={y}")

# Multiple items
person = ("Alice", 25, "Engineer")
name, age, job = person
print(f"Name: {name}, Age: {age}, Job: {job}")

print("\n=== DICTIONARIES ===\n")

# Creating a dictionary
student = {
    "name": "Alice",
    "age": 25,
    "grade": "A"
}
print(f"Dictionary: {student}")

# Access values
print(f"Name: {student['name']}")
print(f"Age: {student['age']}")

# Modify
student["age"] = 26
student["school"] = "MIT"
print(f"Modified: {student}")

# Dictionary methods
print(f"Keys: {student.keys()}")
print(f"Values: {student.values()}")
print(f"Items: {student.items()}")

# Iterating
for key, value in student.items():
    print(f"{key}: {value}")

# Get with default
city = student.get("city", "Unknown")
print(f"City: {city}")

print("\n=== SETS ===\n")

# Sets contain unique values
numbers = {1, 2, 3, 2, 1}
print(f"Set: {numbers}")

numbers.add(4)
print(f"After add: {numbers}")

# Set operations
set1 = {1, 2, 3}
set2 = {3, 4, 5}
print(f"Union: {set1 | set2}")
print(f"Intersection: {set1 & set2}")
print(f"Difference: {set1 - set2}")

print("\n=== STRING METHODS ===\n")

text = "hello world"
print(f"Original: {text}")
print(f"Upper: {text.upper()}")
print(f"Capitalized: {text.capitalize()}")
print(f"Title: {text.title()}")

# Split and join
words = text.split()  # Split by space
print(f"Words: {words}")

joined = "-".join(words)
print(f"Joined: {joined}")

# Replace
text2 = "hello world"
text2 = text2.replace("world", "Python")
print(f"Replace: {text2}")

# Find
index = text.find("world")
print(f"Index of 'world': {index}")
