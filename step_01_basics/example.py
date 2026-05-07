# Example: Python Basics
# This file demonstrates the fundamental concepts of Python

# ===== VARIABLES =====
# Variables store data that we can use later
name = "Alice"
age = 25
height = 5.9
is_student = True

print("=== Variables ===")
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is student:", is_student)

# ===== DATA TYPES =====
print("\n=== Data Types ===")

# Integer - whole numbers
integer_value = 42
print(f"Integer: {integer_value}, Type: {type(integer_value)}")

# Float - decimal numbers
float_value = 3.14159
print(f"Float: {float_value}, Type: {type(float_value)}")

# String - text
string_value = "Hello, Python!"
print(f"String: {string_value}, Type: {type(string_value)}")

# Boolean - True or False
boolean_value = True
print(f"Boolean: {boolean_value}, Type: {type(boolean_value)}")

# ===== ARITHMETIC OPERATIONS =====
print("\n=== Arithmetic ===")
a = 10
b = 3

print(f"Addition: {a} + {b} = {a + b}")
print(f"Subtraction: {a} - {b} = {a - b}")
print(f"Multiplication: {a} * {b} = {a * b}")
print(f"Division: {a} / {b} = {a / b}")
print(f"Floor Division: {a} // {b} = {a // b}")
print(f"Modulo: {a} % {b} = {a % b}")
print(f"Exponent: {a} ** {b} = {a ** 3}")

# ===== STRING OPERATIONS =====
print("\n=== String Operations ===")
first_name = "John"
last_name = "Doe"

# Concatenation (joining strings)
full_name = first_name + " " + last_name
print(f"Full name: {full_name}")

# String methods
text = "python programming"
print(f"Original: {text}")
print(f"Uppercase: {text.upper()}")
print(f"Capitalize: {text.capitalize()}")
print(f"Replace: {text.replace('python', 'Python')}")

# ===== PRINTING OUTPUT =====
print("\n=== Different Print Methods ===")
print("Simple print")
print("Multiple", "values", "separated", "by", "comma")
print(f"F-string with variable: {age}")

# ===== GETTING USER INPUT =====
print("\n=== Getting User Input ===")
user_name = input("What is your name? ")
user_age = input("What is your age? ")
print(f"Hello, {user_name}! You are {user_age} years old.")

