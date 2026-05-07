# Solutions: Step 8 - Error Handling

print("=" * 50)
print("SOLUTION 1: Integer Conversion")
print("=" * 50)
try:
    num = int(input("Enter a number: "))
    print(f"You entered: {num}")
except ValueError:
    print("That's not a valid number!")

print("\n" + "=" * 50)
print("SOLUTION 2: Division")
print("=" * 50)
try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    result = a / b
    print(f"Result: {result}")
except ZeroDivisionError:
    print("Cannot divide by zero!")
except ValueError:
    print("Invalid input!")

print("\n" + "=" * 50)
print("SOLUTION 3: List Access")
print("=" * 50)
try:
    items = [1, 2, 3]
    print(items[10])
except IndexError:
    print("Index out of range!")

print("\n" + "=" * 50)
print("SOLUTION 4: File Reading")
print("=" * 50)
try:
    with open("missing.txt", "r") as f:
        content = f.read()
except FileNotFoundError:
    print("File not found!")

print("\n" + "=" * 50)
print("SOLUTION 5: Dictionary Access")
print("=" * 50)
try:
    data = {"name": "Alice"}
    print(data["age"])
except KeyError:
    print("Key not found!")

print("\n" + "=" * 50)
print("SOLUTION 6: Custom Validation")
print("=" * 50)
def validate_password(pwd):
    if len(pwd) < 8:
        raise ValueError("Password too short!")
    return True

try:
    validate_password("short")
except ValueError as e:
    print(f"Error: {e}")
