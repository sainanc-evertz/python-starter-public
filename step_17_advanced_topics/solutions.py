# Solutions: Step 13 - Advanced Topics

import time

print("=" * 50)
print("SOLUTION 1: List Comprehensions")
print("=" * 50)

squares = [x ** 2 for x in range(1, 11)]
print(f"Squares: {squares}")

evens = [x for x in range(1, 21) if x % 2 == 0]
print(f"Evens: {evens}")

divisible_by_3 = [x for x in range(1, 31) if x % 3 == 0]
print(f"Divisible by 3: {divisible_by_3}")

print("\n" + "=" * 50)
print("SOLUTION 2: Dictionary Comprehensions")
print("=" * 50)

squares_dict = {x: x ** 2 for x in range(1, 6)}
print(f"Number-Square dict: {squares_dict}")

words = ["python", "java", "go", "rust"]
word_lengths = {w: len(w) for w in words}
print(f"Word lengths: {word_lengths}")

print("\n" + "=" * 50)
print("SOLUTION 3: Lambda Functions")
print("=" * 50)

numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(f"Doubled: {doubled}")

odds = list(filter(lambda x: x % 2 != 0, numbers))
print(f"Odds: {odds}")

tuples = [(3, "c"), (1, "a"), (2, "b")]
sorted_tuples = sorted(tuples, key=lambda x: x[0])
print(f"Sorted tuples: {sorted_tuples}")

print("\n" + "=" * 50)
print("SOLUTION 4: Generators")
print("=" * 50)

def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

print("Fibonacci:", list(fibonacci(8)))

def squares_gen(n):
    for i in range(1, n + 1):
        yield i ** 2

print("Squares:", list(squares_gen(5)))

print("\n" + "=" * 50)
print("SOLUTION 5: Decorators")
print("=" * 50)

call_count = {}

def count_calls(func):
    def wrapper(*args, **kwargs):
        if func.__name__ not in call_count:
            call_count[func.__name__] = 0
        call_count[func.__name__] += 1
        return func(*args, **kwargs)
    return wrapper

@count_calls
def greet(name):
    return f"Hello, {name}!"

greet("Alice")
greet("Bob")
print(f"Greet called {call_count['greet']} times")

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Execution time: {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(0.1)
    return "Done"

slow_function()

print("\n" + "=" * 50)
print("SOLUTION 6: Context Manager")
print("=" * 50)

class MyResource:
    def __enter__(self):
        print("Acquiring resource")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Releasing resource")
    
    def do_something(self):
        print("Using resource")

with MyResource() as resource:
    resource.do_something()
