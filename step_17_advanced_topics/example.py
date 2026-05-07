# Example: Advanced Python Topics

print("=== LIST COMPREHENSIONS ===\n")

# Traditional loop
squares = []
for x in range(5):
    squares.append(x ** 2)
print(f"Squares (loop): {squares}")

# List comprehension
squares = [x ** 2 for x in range(5)]
print(f"Squares (comprehension): {squares}")

# With condition
even_squares = [x ** 2 for x in range(10) if x % 2 == 0]
print(f"Even squares: {even_squares}")

print("\n=== DICTIONARY COMPREHENSIONS ===\n")

word_lengths = {word: len(word) for word in ["apple", "banana", "cherry"] if len(word) > 5}
print(f"Word lengths: {word_lengths}")

print("\n=== LAMBDA FUNCTIONS ===\n")

# Simple lambda
square = lambda x: x ** 2
print(f"Lambda square(5): {square(5)}")

# With map
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(f"Doubled: {doubled}")

# With filter
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Evens: {evens}")

print("\n=== GENERATORS ===\n")

def count_up_to(n):
    i = 0
    while i < n:
        yield i
        i += 1

print("Generator output:")
for num in count_up_to(5):
    print(num)

print("\n=== DECORATORS ===\n")

def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before function call")
        result = func(*args, **kwargs)
        print("After function call")
        return result
    return wrapper

@my_decorator
def say_hello(name):
    print(f"Hello, {name}!")

say_hello("Alice")

print("\n=== CONTEXT MANAGERS ===\n")

with open("example.txt", "w") as f:
    f.write("Hello, World!")
    print("File opened and written")

print("File automatically closed")
