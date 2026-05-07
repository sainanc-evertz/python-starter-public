# Example: Error Handling

print("=== TRY/EXCEPT ===\n")

try:
    number = int("not a number")
except ValueError:
    print("Error: That's not a valid number!")

print("\n=== MULTIPLE EXCEPTIONS ===\n")

try:
    result = 10 / int("0")
except ValueError:
    print("Invalid number")
except ZeroDivisionError:
    print("Cannot divide by zero!")

print("\n=== ELSE AND FINALLY ===\n")

try:
    num = int("42")
except ValueError:
    print("Invalid number")
else:
    print(f"Success! Number is {num}")
finally:
    print("This always runs")

print("\n=== CUSTOM EXCEPTIONS ===\n")

def validate_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age > 150:
        raise ValueError("Age seems unrealistic")
    return True

try:
    validate_age(-5)
except ValueError as e:
    print(f"Error: {e}")

print("\n=== FILE ERROR HANDLING ===\n")

try:
    with open("nonexistent.txt", "r") as f:
        content = f.read()
except FileNotFoundError:
    print("File not found!")
except IOError:
    print("IO error occurred")

print("\n=== GENERIC EXCEPTION ===\n")

try:
    data = {"name": "Alice"}
    print(data["age"])
except KeyError as e:
    print(f"Key not found: {e}")
except Exception as e:
    print(f"Generic error: {e}")
