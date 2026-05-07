# Quick Reference Guide

## Getting Started

### First Time Setup (Steps 10+)
```bash
# Navigate to project
cd python-starter

# Create virtual environment
python3 -m venv venv

# Activate it (macOS/Linux)
source venv/bin/activate

# Activate it (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Check installation
pip list
```

### Running Examples
```bash
# Any step without external libraries
python3 step_01_basics/example.py

# Steps with external libraries (after pip install)
python3 step_11_web_apis/example.py
python3 step_12_data_analysis/example.py
```

### Learning Workflow
```bash
# 1. Read the concept
cat step_01_basics/README.md

# 2. See it in action
python3 step_01_basics/example.py

# 3. Try exercises yourself
# (edit step_01_basics/exercises.py - uncomment and solve)

# 4. Check solutions
python3 step_01_basics/solutions.py

# 5. Repeat for each step!
```

## Python Syntax Quick Reference

### Variables & Types
```python
name = "Alice"           # String
age = 25                 # Integer
height = 5.7             # Float
is_student = True        # Boolean
```

### Lists, Tuples, Dicts
```python
lst = [1, 2, 3]         # List (mutable)
tup = (1, 2, 3)         # Tuple (immutable)
dct = {"key": "value"}  # Dictionary
st = {1, 2, 3}          # Set (unique)
```

### Control Flow
```python
if condition:
    # Do something
elif other_condition:
    # Do something else
else:
    # Default

for item in list:
    # Loop through

while condition:
    # Keep looping
```

### Functions
```python
def greet(name):
    return f"Hello, {name}!"

result = greet("Alice")
```

### Classes
```python
class Dog:
    def __init__(self, name):
        self.name = name
    
    def bark(self):
        print(f"{self.name} says Woof!")

dog = Dog("Buddy")
dog.bark()
```

### File Operations
```python
# Read
with open("file.txt", "r") as f:
    content = f.read()

# Write
with open("file.txt", "w") as f:
    f.write("Hello")

# Append
with open("file.txt", "a") as f:
    f.write("More text")
```

### Error Handling
```python
try:
    # Risky code
    result = 10 / int("zero")
except ValueError:
    print("Invalid number!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
finally:
    print("Always runs")
```

## Common Commands

### pip (Package Manager)
```bash
pip install package_name           # Install
pip install package_name==1.2.3    # Specific version
pip install -r requirements.txt    # Install from file
pip list                           # Show installed
pip show package_name              # Package info
pip freeze > requirements.txt      # Save current packages
```

### Virtual Environment
```bash
python3 -m venv venv              # Create
source venv/bin/activate          # Activate (Mac/Linux)
venv\Scripts\activate             # Activate (Windows)
deactivate                        # Deactivate
```

### Python
```bash
python3 file.py                   # Run script
python3 -c "print('hello')"       # Run command
python3 -m pdb script.py          # Debug
python3 -i script.py              # Interactive mode
```

## Project Structure

```
step_XX_name/
├── README.md        ← Read this first!
├── example.py       ← See it work
├── exercises.py     ← Try these
└── solutions.py     ← Check your work
```

## 13 Steps Overview

| # | Step | Main Topic | Files |
|---|------|-----------|-------|
| 1 | Basics | Variables, types, printing | 4 |
| 2 | Control Flow | if/else, loops | 4 |
| 3 | Functions | Defining & using functions | 4 |
| 4 | Data Structures | Lists, dicts, tuples, sets | 4 |
| 5 | File I/O | Reading & writing files | 4 |
| 6 | OOP | Classes, inheritance | 4 |
| 7 | Modules | Standard library | 4 |
| 8 | Error Handling | try/except, debugging | 4 |
| 9 | Virtual Env | pip, requirements.txt | 4 |
| 10 | Libraries | numpy, pandas, requests | 4 |
| 11 | Web APIs | HTTP, JSON | 4 |
| 12 | Data Analysis | pandas, matplotlib | 4 |
| 13 | Advanced | Comprehensions, generators | 4 |

**Total: 13 steps × 4 files = 52 educational files**

## Helpful Python Functions

```python
# String
len(string)              # Length
string.upper()           # Uppercase
string.lower()           # Lowercase
string.split()           # Split into list
"".join(list)            # Join list to string

# List
len(list)                # Length
list.append(item)        # Add item
list.remove(item)        # Remove item
list.sort()              # Sort list
list.reverse()           # Reverse

# Dict
dict.keys()              # Get keys
dict.values()            # Get values
dict.items()             # Get key-value pairs
dict.get(key, default)   # Get with default

# Input/Output
print(value)             # Print to screen
input(prompt)            # Get user input

# Type conversion
int(value)               # Convert to integer
float(value)             # Convert to float
str(value)               # Convert to string
list(value)              # Convert to list

# Math
abs(number)              # Absolute value
round(number, decimals)  # Round
min(list)                # Minimum
max(list)                # Maximum
sum(list)                # Sum

# Loops
range(start, stop, step) # Generate numbers
enumerate(list)          # Index and item
zip(list1, list2)        # Pair elements

# Check type
type(value)              # What type is it?
isinstance(value, type)  # Is it this type?
```

## Common Mistakes to Avoid

```python
# ❌ Wrong                          # ✅ Right
if x = 5:                           if x == 5:
list[10] (out of range)            list[len(list)-1]
dict['key'] (missing key)          dict.get('key', default)
for i in 5:                        for i in range(5):
def function(x, y):               def function(x, y=default):
    return x, y, z                     return x, y
```

## Getting Help

```python
# Python built-in help
help(function_name)
help(list)           # Help on list methods
help(str.upper)      # Help on specific method

# Check documentation
dir(object)          # List all methods
type(value)          # What type is it?
```

## Debugging Tips

```python
# Print debugging
print(f"Variable: {variable}")
print(f"Type: {type(variable)}")
print("Code reached here")

# Assertions
assert condition, "Error message"

# Try-except for testing
try:
    # Your code
except Exception as e:
    print(f"Error: {e}")
```

## Remember

- 🐍 Python is case-sensitive: `x` ≠ `X`
- 🔍 Indentation matters - use 4 spaces
- 📝 Comments start with `#`
- 📚 Read the error message carefully
- 🔄 Experiment - the best way to learn
- 💾 Save your work often!

## Next Steps After This Course

- **Web Development**: Django, Flask
- **Data Science**: scikit-learn, TensorFlow
- **Automation**: Scripting, task automation
- **Game Development**: Pygame
- **Machine Learning**: Deep learning frameworks
- **Desktop Apps**: PyQt, Tkinter
- **Web Scraping**: BeautifulSoup, Scrapy

---

**Good luck with your Python learning journey! 🚀**

For detailed information, see the README.md and LEARNING_GUIDE.md files.
