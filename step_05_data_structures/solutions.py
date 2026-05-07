# Solutions: Step 4 - Data Structures

print("=" * 50)
print("SOLUTION 1: List Operations")
print("=" * 50)
numbers = [3, 1, 4, 1, 5]
print(f"Original: {numbers}")
numbers.append(9)
print(f"After append: {numbers}")
numbers.remove(1)
print(f"After remove: {numbers}")
numbers.sort()
print(f"Sorted: {numbers}")

print("\n" + "=" * 50)
print("SOLUTION 2: Dictionary Manipulation")
print("=" * 50)
student = {"name": "Alice", "age": 25, "grade": "A", "school": "MIT"}
student["email"] = "alice@mit.edu"
student["age"] = 26
for key, value in student.items():
    print(f"{key}: {value}")

print("\n" + "=" * 50)
print("SOLUTION 3: Tuple Unpacking")
print("=" * 50)
info = ("Bob", 30, "New York")
name, age, city = info
print(f"Name: {name}, Age: {age}, City: {city}")

print("\n" + "=" * 50)
print("SOLUTION 4: Set Operations")
print("=" * 50)
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
print(f"Union: {set1 | set2}")
print(f"Intersection: {set1 & set2}")
print(f"Difference: {set1 - set2}")

print("\n" + "=" * 50)
print("SOLUTION 5: List of Dictionaries")
print("=" * 50)
people = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 30},
    {"name": "Charlie", "age": 28}
]
for person in people:
    print(f"Name: {person['name']}")

print("\n" + "=" * 50)
print("SOLUTION 6: String Analysis")
print("=" * 50)
sentence = input("Enter a sentence: ")
print(f"Uppercase: {sentence.upper()}")
print(f"Lowercase: {sentence.lower()}")
print(f"Word count: {len(sentence.split())}")
new_sentence = sentence.replace("a", "X")
print(f"After replace: {new_sentence}")

print("\n" + "=" * 50)
print("SOLUTION 7: Nested Data")
print("=" * 50)
book = {
    "title": "Python Basics",
    "author": "John Doe",
    "pages": 350,
    "chapters": ["Intro", "Variables", "Functions", "OOP"]
}
print(f"Title: {book['title']}")
print(f"Author: {book['author']}")
print(f"Chapters: {book['chapters']}")
print(f"First chapter: {book['chapters'][0]}")
