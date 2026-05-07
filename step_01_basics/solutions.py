# Solutions: Step 1 - Python Basics
# Compare your solutions with these!

print("=" * 50)
print("SOLUTION 1: Variables and Data Types")
print("=" * 50)

name = "Alice"
age = 25
height = 5.7
likes_python = True

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Height: {height}m")
print(f"Likes Python: {likes_python}")

print("\n" + "=" * 50)
print("SOLUTION 2: Arithmetic")
print("=" * 50)

x = 15
y = 4

print(f"Addition: {x} + {y} = {x + y}")
print(f"Subtraction: {x} - {y} = {x - y}")
print(f"Multiplication: {x} * {y} = {x * y}")
print(f"Division: {x} / {y} = {x / y}")
print(f"Floor Division: {x} // {y} = {x // y}")
print(f"Modulo: {x} % {y} = {x % y}")

print("\n" + "=" * 50)
print("SOLUTION 3: String Manipulation")
print("=" * 50)

quote = "The best time to learn Python is now!"

print(f"Original: {quote}")
print(f"Uppercase: {quote.upper()}")
print(f"Lowercase: {quote.lower()}")
print(f"Length: {len(quote)}")
print(f"First 5 chars: {quote[:5]}")

print("\n" + "=" * 50)
print("SOLUTION 4: Rectangle Area")
print("=" * 50)

length = 10
width = 5
area = length * width

print(f"Length: {length}")
print(f"Width: {width}")
print(f"Area: {area} square units")

print("\n" + "=" * 50)
print("SOLUTION 5: Temperature Conversion")
print("=" * 50)

fahrenheit = 32
celsius = (fahrenheit - 32) * 5 / 9

print(f"{fahrenheit}°F = {celsius:.1f}°C")

print("\n" + "=" * 50)
print("SOLUTION 6: User Input Greeting")
print("=" * 50)

first = input("Enter your first name: ")
last = input("Enter your last name: ")
greeting = f"Hello, {first} {last}!"

print(greeting)
