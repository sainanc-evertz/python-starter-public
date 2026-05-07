# Step 3: Functions

## 🎯 What You'll Learn
- Creating reusable code blocks (functions)
- Passing data to functions (parameters)
- Getting data back from functions (return values)
- Local vs. global variables
- Default parameters and keyword arguments

## 📚 Key Concepts

### What is a Function?
A function is a reusable block of code that performs a specific task. Instead of writing the same code multiple times, you write it once in a function and call it whenever needed.

### Defining Functions
```python
def greet(name):
    print(f"Hello, {name}!")

greet("Alice")  # Output: Hello, Alice!
```

### Return Values
Functions can send data back using the `return` keyword:

```python
def add(a, b):
    return a + b

result = add(5, 3)
print(result)  # Output: 8
```

### Parameters and Arguments
- **Parameters**: Variables in the function definition
- **Arguments**: Values passed when calling the function

```python
def multiply(a, b):  # a and b are parameters
    return a * b

result = multiply(4, 5)  # 4 and 5 are arguments
```

### Default Parameters
Provide default values for parameters:

```python
def greet(name="Friend"):
    print(f"Hello, {name}!")

greet()           # Uses default: Hello, Friend!
greet("Bob")      # Uses provided value: Hello, Bob!
```

### Keyword Arguments
Call functions using parameter names:

```python
def describe_pet(animal="dog", name="Buddy"):
    print(f"I have a {animal} named {name}")

describe_pet(name="Rex", animal="cat")
describe_pet(animal="parrot")
```

### Scope
Variables inside a function are **local** (only exist inside that function). Variables outside are **global**.

```python
x = 10  # global

def my_function():
    x = 5  # local
    print(x)  # Prints 5

my_function()
print(x)  # Prints 10
```

## 🔑 Key Takeaways
1. ✅ Use `def` to define a function
2. ✅ Functions make code reusable and organized
3. ✅ Use `return` to send data back from a function
4. ✅ Parameters act as variables inside the function
5. ✅ Functions can have default parameters

## 💾 Common Mistakes to Avoid
- ❌ Calling a function before defining it
- ❌ Forgetting parentheses when calling a function
- ❌ Confusing parameters with arguments
- ❌ Not using `return` when you need to get data from a function

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises