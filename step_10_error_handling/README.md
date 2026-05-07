# Step 8: Error Handling and Debugging

## 🎯 What You'll Learn
- Understanding exceptions and errors
- Using try/except blocks
- Catching specific errors
- Raising your own exceptions
- Debugging strategies and tools

## 📚 Key Concepts

### What are Exceptions?
Exceptions are errors that occur during program execution. Instead of crashing, you can handle them gracefully.

### try/except Blocks
Basic error handling:

```python
try:
    number = int("not a number")
except ValueError:
    print("That's not a valid number!")

# Output: That's not a valid number!
```

### Catching Multiple Exceptions
```python
try:
    result = 10 / 0
except ValueError:
    print("Invalid value")
except ZeroDivisionError:
    print("Cannot divide by zero!")
except Exception as e:
    print(f"An error occurred: {e}")
```

### else and finally
```python
try:
    number = int("42")
except ValueError:
    print("Not a number")
else:
    print(f"Success! The number is {number}")
finally:
    print("This always runs")

# Output:
# Success! The number is 42
# This always runs
```

### Common Built-in Exceptions
- `ValueError` - Wrong value type
- `TypeError` - Wrong data type
- `KeyError` - Dictionary key not found
- `IndexError` - List index out of range
- `FileNotFoundError` - File doesn't exist
- `ZeroDivisionError` - Division by zero
- `AttributeError` - Attribute doesn't exist

### Raising Your Own Exceptions
```python
def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age < 18:
        raise ValueError("Must be at least 18")
    return True

try:
    check_age(-5)
except ValueError as e:
    print(f"Error: {e}")
```

### Debugging Strategies
1. **Print Debugging** - Add print statements
2. **Use assertions** - Verify assumptions
3. **Use debugger** - Step through code
4. **Read error messages** - They tell you what went wrong
5. **Isolate the problem** - Test small pieces

```python
# Assertions
def process_number(n):
    assert isinstance(n, int), "n must be an integer"
    assert n > 0, "n must be positive"
    return n * 2

print(process_number(5))  # Works
# print(process_number(-1))  # AssertionError: n must be positive
```

## 🔑 Key Takeaways
1. ✅ Use try/except to handle errors gracefully
2. ✅ Catch specific exceptions, not just general `Exception`
3. ✅ Use `finally` for cleanup code that always runs
4. ✅ Raise exceptions with meaningful error messages
5. ✅ Learn to read error messages - they help!

## 💾 Common Mistakes to Avoid
- ❌ Using bare `except:` with no exception type
- ❌ Catching too broad exceptions (e.g., catching all `Exception`)
- ❌ Not providing useful error messages
- ❌ Ignoring the error message and trying to debug blindly
- ❌ Not testing edge cases

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
