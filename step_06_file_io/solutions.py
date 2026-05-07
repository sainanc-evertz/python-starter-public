# Solutions: Step 5 - File I/O

import json
import csv

print("=" * 50)
print("SOLUTION 1: Create and Read")
print("=" * 50)

with open("names.txt", "w") as f:
    f.write("Alice\n")
    f.write("Bob\n")
    f.write("Charlie\n")

with open("names.txt", "r") as f:
    for line in f:
        print(line.strip())

print("\n" + "=" * 50)
print("SOLUTION 2: Append to File")
print("=" * 50)

with open("append_test.txt", "w") as f:
    f.write("Original text\n")

with open("append_test.txt", "a") as f:
    f.write("Appended text\n")

with open("append_test.txt", "r") as f:
    print(f.read())

print("=" * 50)
print("SOLUTION 3: Count Lines")
print("=" * 50)

with open("lines.txt", "w") as f:
    f.write("Line 1\nLine 2\nLine 3\nLine 4\n")

with open("lines.txt", "r") as f:
    lines = f.readlines()
    print(f"Total lines: {len(lines)}")

print("\n" + "=" * 50)
print("SOLUTION 4: JSON Storage")
print("=" * 50)

person = {"name": "Alice", "age": 25, "city": "NYC"}
with open("person.json", "w") as f:
    json.dump(person, f)

with open("person.json", "r") as f:
    loaded = json.load(f)
    print(loaded)

print("\n" + "=" * 50)
print("SOLUTION 5: CSV Processing")
print("=" * 50)

with open("products.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Name", "Price", "Quantity"])
    writer.writerow(["Apple", 1.50, 100])
    writer.writerow(["Banana", 0.75, 150])

with open("products.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)

print("\n" + "=" * 50)
print("SOLUTION 6: Word Count")
print("=" * 50)

with open("words.txt", "w") as f:
    f.write("This is a test file. It contains many words.")

with open("words.txt", "r") as f:
    content = f.read()
    word_count = len(content.split())
    print(f"Total words: {word_count}")
