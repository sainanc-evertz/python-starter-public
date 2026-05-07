# Example: Control Flow
# Demonstrates if/else statements, loops, and boolean logic

print("=== IF/ELSE STATEMENTS ===\n")

age = 20

if age >= 18:
    print(f"You are {age} years old - you are an adult")
else:
    print(f"You are {age} years old - you are a minor")

# Using elif for multiple conditions
score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"Score: {score}, Grade: {grade}")

# Boolean logic with and/or/not
age = 25
has_license = True

if age >= 18 and has_license:
    print("You can drive!")

if age < 13 or age > 65:
    print("You get a discount")

print("\n=== FOR LOOPS ===\n")

# Loop through a range
for i in range(5):
    print(f"Count: {i}")

# Loop through a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"I like {fruit}")

# Using enumerate to get both index and value
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# Nested loops
print("\nMultiplication table:")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} * {j} = {i * j}")

print("\n=== WHILE LOOPS ===\n")

count = 0
while count < 5:
    print(f"Count: {count}")
    count += 1

# Using break to exit loop
print("\nLoop with break:")
for i in range(10):
    if i == 3:
        print("Found 3! Breaking...")
        break
    print(f"Number: {i}")

# Using continue to skip iteration
print("\nLoop with continue (skip even numbers):")
for i in range(6):
    if i % 2 == 0:
        continue
    print(f"Odd number: {i}")

print("\n=== COMPLEX CONDITIONS ===\n")

number = 15

if number > 0 and number < 20:
    print(f"{number} is between 0 and 20")
    if number % 2 == 0:
        print(f"{number} is even")
    else:
        print(f"{number} is odd")
