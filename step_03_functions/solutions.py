# Solutions: Step 3 - Functions

print("=" * 50)
print("SOLUTION 1: Simple Calculator")
print("=" * 50)

def calculate(a, b, operation):
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            return "Cannot divide by zero"
        return a / b
    else:
        return "Unknown operation"

print(f"5 + 3 = {calculate(5, 3, 'add')}")
print(f"10 - 4 = {calculate(10, 4, 'subtract')}")
print(f"6 * 7 = {calculate(6, 7, 'multiply')}")
print(f"15 / 3 = {calculate(15, 3, 'divide')}")

print("\n" + "=" * 50)
print("SOLUTION 2: Factorial")
print("=" * 50)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(f"factorial(5) = {factorial(5)}")
print(f"factorial(0) = {factorial(0)}")

print("\n" + "=" * 50)
print("SOLUTION 3: Check Prime")
print("=" * 50)

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

print(f"is_prime(7) = {is_prime(7)}")
print(f"is_prime(10) = {is_prime(10)}")
print(f"is_prime(2) = {is_prime(2)}")

print("\n" + "=" * 50)
print("SOLUTION 4: Temperature Converter")
print("=" * 50)

def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

print(f"0°C = {celsius_to_fahrenheit(0)}°F")
print(f"32°F = {fahrenheit_to_celsius(32)}°C")

print("\n" + "=" * 50)
print("SOLUTION 5: List Processor")
print("=" * 50)

def process_list(numbers, operation="sum"):
    if operation == "sum":
        return sum(numbers)
    elif operation == "average":
        return sum(numbers) / len(numbers)
    elif operation == "max":
        return max(numbers)
    elif operation == "min":
        return min(numbers)

nums = [1, 2, 3, 4, 5]
print(f"Sum: {process_list(nums)}")
print(f"Average: {process_list(nums, 'average')}")
print(f"Max: {process_list(nums, 'max')}")
print(f"Min: {process_list(nums, 'min')}")

print("\n" + "=" * 50)
print("SOLUTION 6: Greet All")
print("=" * 50)

def greet_all(*names):
    for name in names:
        print(f"Hello, {name}!")

greet_all("Alice", "Bob", "Charlie")
