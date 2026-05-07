# Step 13: Advanced Topics

## 🎯 What You'll Learn
- List and dictionary comprehensions
- Generators and iterators
- Decorators for extending function behavior
- Context managers for resource management
- Lambda functions for quick operations

## 📚 Key Concepts

### List Comprehensions
A concise way to create lists:

```python
# Traditional loop
squares = []
for x in range(5):
    squares.append(x ** 2)
# squares = [0, 1, 4, 9, 16]

# List comprehension
squares = [x ** 2 for x in range(5)]

# With condition
even_squares = [x ** 2 for x in range(10) if x % 2 == 0]

# Nested
matrix = [[i*j for j in range(3)] for i in range(3)]
```

### Dictionary Comprehensions
Create dictionaries efficiently:

```python
# Create a dictionary
squares_dict = {x: x**2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# Filter and transform
words = ["apple", "banana", "cherry"]
word_lengths = {word: len(word) for word in words if len(word) > 5}
```

### Set Comprehensions
Similar to list comprehensions:

```python
# Create a set
unique_squares = {x**2 for x in [1, 2, 2, 3, 3, 3]}
# {1, 4, 9}
```

### Lambda Functions
Anonymous functions for quick, simple operations:

```python
# Lambda function
square = lambda x: x ** 2
print(square(5))  # 25

# With map()
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))

# With filter()
numbers = [1, 2, 3, 4, 5, 6]
evens = list(filter(lambda x: x % 2 == 0, numbers))

# With sorted()
tuples = [(3, "c"), (1, "a"), (2, "b")]
sorted_tuples = sorted(tuples, key=lambda x: x[0])
```

### Generators
Memory-efficient functions that yield values one at a time:

```python
# Generator function
def count_up_to(n):
    i = 0
    while i < n:
        yield i  # Pauses here and returns i
        i += 1

# Use the generator
for number in count_up_to(5):
    print(number)  # Prints 0, 1, 2, 3, 4

# Generator expression
squares = (x**2 for x in range(5))
print(next(squares))  # 0
print(next(squares))  # 1
```

### Iterators
Objects that can be iterated over:

```python
class CountUp:
    def __init__(self, max):
        self.max = max
        self.current = 0
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current < self.max:
            self.current += 1
            return self.current
        else:
            raise StopIteration

for number in CountUp(3):
    print(number)  # 1, 2, 3
```

### Decorators
Functions that modify other functions:

```python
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
# Output:
# Before function call
# Hello, Alice!
# After function call
```

### Common Decorators
```python
# @staticmethod - Function that doesn't use self
class Math:
    @staticmethod
    def add(a, b):
        return a + b

print(Math.add(5, 3))  # 8

# @classmethod - Function that uses class, not instance
class Counter:
    count = 0
    
    @classmethod
    def increment(cls):
        cls.count += 1

# @property - Access method as an attribute
class Person:
    def __init__(self, age):
        self._age = age
    
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value

p = Person(25)
print(p.age)  # 25
p.age = 26    # Calls setter
```

### Context Managers
Manage resource setup and cleanup:

```python
# Manual resource management
file = open("myfile.txt", "r")
try:
    content = file.read()
finally:
    file.close()

# Using context manager (automatic cleanup)
with open("myfile.txt", "r") as file:
    content = file.read()
# File is automatically closed

# Creating a custom context manager
class MyResource:
    def __enter__(self):
        print("Acquiring resource")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("Releasing resource")

with MyResource() as resource:
    print("Using resource")
```

## 🔑 Key Takeaways
1. ✅ Comprehensions are concise and efficient
2. ✅ Generators save memory by yielding values one at a time
3. ✅ Decorators extend function behavior without modifying the original
4. ✅ Lambda functions are useful for simple, one-time operations
5. ✅ Context managers ensure proper resource cleanup

## 💾 Common Mistakes to Avoid
- ❌ Overusing lambda - use regular functions for complex logic
- ❌ Forgetting that generators are exhausted after iteration
- ❌ Creating overly complex comprehensions (readability matters!)
- ❌ Not returning `self` in context manager's `__enter__`
- ❌ Misunderstanding decorator syntax and order

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
