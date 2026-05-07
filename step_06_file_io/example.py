# Example: File I/O

import json
import csv

print("=== READING FILES ===\n")

# Create a test file
with open("test.txt", "w") as f:
    f.write("Line 1\n")
    f.write("Line 2\n")
    f.write("Line 3\n")

# Read entire file
with open("test.txt", "r") as f:
    content = f.read()
    print("Read entire file:")
    print(content)

# Read line by line
print("\nRead line by line:")
with open("test.txt", "r") as f:
    for line in f:
        print(line.strip())

# Read all lines into a list
with open("test.txt", "r") as f:
    lines = f.readlines()
    print(f"\nRead as list: {lines}")

print("\n=== WRITING TO FILES ===\n")

# Write to file (overwrites)
with open("output.txt", "w") as f:
    f.write("Hello, World!\n")
    f.write("This is line 2\n")

print("Wrote to output.txt")

# Append to file
with open("output.txt", "a") as f:
    f.write("This is appended\n")

print("Appended to output.txt")

print("\n=== WORKING WITH JSON ===\n")

# Write JSON
data = {
    "name": "Alice",
    "age": 25,
    "hobbies": ["reading", "coding", "gaming"]
}

with open("data.json", "w") as f:
    json.dump(data, f, indent=2)

print("Wrote to data.json")

# Read JSON
with open("data.json", "r") as f:
    loaded_data = json.load(f)
    print(f"Read JSON: {loaded_data}")

print("\n=== WORKING WITH CSV ===\n")

# Write CSV
with open("data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Age", "City"])
    writer.writerow(["Alice", 25, "NYC"])
    writer.writerow(["Bob", 30, "LA"])

print("Wrote to data.csv")

# Read CSV
with open("data.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
