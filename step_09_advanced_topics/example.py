# Example: Advanced Topics

# List comprehensions
squares = [x*x for x in range(5)]
print(squares)

# Generators
def count_up_to(n):
    count = 1
    while count <= n:
        yield count
        count += 1
for num in count_up_to(3):
    print(num)

# Decorators
def my_decorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper

@my_decorator
def say_hi():
    print("Hi!")
say_hi()

# Context managers
with open("test.txt", "w") as f:
    f.write("Hello!")
