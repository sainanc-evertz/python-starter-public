# Example: Functions

print("=== BASIC FUNCTIONS ===\n")

def greet(name):
    """A simple function that greets someone"""
    print(f"Hello, {name}!")

greet("Alice")
greet("Bob")

# Function with return value
def add(a, b):
    return a + b

result = add(5, 3)
print(f"5 + 3 = {result}")

print("\n=== FUNCTION WITH MULTIPLE PARAMETERS ===\n")

def describe_person(name, age, city="Unknown"):
    print(f"{name} is {age} years old and lives in {city}")

describe_person("Alice", 25)
describe_person("Bob", 30, "New York")

print("\n=== DEFAULT PARAMETERS ===\n")

def power(base, exponent=2):
    return base ** exponent

print(f"2^2 = {power(2)}")
print(f"2^3 = {power(2, 3)}")

print("\n=== VARIABLE-LENGTH ARGUMENTS ===\n")

def sum_all(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(f"Sum: {sum_all(1, 2, 3)}")
print(f"Sum: {sum_all(1, 2, 3, 4, 5)}")

print("\n=== KEYWORD ARGUMENTS ===\n")

def print_info(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_info(name="Alice", age=25, city="NYC")

print("\n=== SCOPE ===\n")

x = 10  # Global variable

def my_function():
    x = 5  # Local variable
    print(f"Inside function: x = {x}")

my_function()
print(f"Outside function: x = {x}")
