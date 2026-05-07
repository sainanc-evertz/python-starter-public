# Step 7: Modules and Packages

## 🎯 What You'll Learn
- Importing and using modules
- Exploring the Python standard library
- Creating your own modules
- Organizing code into packages
- Understanding namespaces

## 📚 Key Concepts

### What is a Module?
A module is a Python file that contains code (functions, classes, variables) that you can reuse in other files.

### Importing Modules
```python
# Import entire module
import math
print(math.sqrt(16))  # Output: 4.0

# Import specific items
from math import sqrt, pi
print(sqrt(16))  # Output: 4.0
print(pi)        # Output: 3.14159...

# Import with alias
import numpy as np
arr = np.array([1, 2, 3])

# Import everything (not recommended)
from math import *
```

### Common Standard Library Modules
```python
import random
print(random.randint(1, 10))  # Random number

import datetime
today = datetime.date.today()
print(today)

import os
print(os.path.exists("myfile.txt"))

import json
data = json.loads('{"name": "Alice"}')

import re
pattern = re.search(r"\d+", "abc123def")
```

### Creating Your Own Module
Create a file `my_module.py`:
```python
def greet(name):
    return f"Hello, {name}!"

def add(a, b):
    return a + b

PI = 3.14159
```

Then use it:
```python
import my_module
print(my_module.greet("Alice"))
print(my_module.add(5, 3))
```

### Packages
A package is a directory containing modules and an `__init__.py` file.

```
my_package/
    __init__.py
    module1.py
    module2.py
    sub_package/
        __init__.py
        module3.py
```

Access like this:
```python
from my_package.module1 import my_function
from my_package.sub_package.module3 import another_function
```

### The `if __name__ == "__main__"` Pattern
Used to write code that only runs when the file is executed directly, not when imported:

```python
def greet(name):
    return f"Hello, {name}!"

if __name__ == "__main__":
    print(greet("World"))  # Only runs if file is executed directly
```

## 🔑 Key Takeaways
1. ✅ Modules help organize and reuse code
2. ✅ Use `import` to include modules in your project
3. ✅ The standard library has tons of useful modules
4. ✅ Create your own modules to organize your code
5. ✅ Use `if __name__ == "__main__"` for testing

## 💾 Common Mistakes to Avoid
- ❌ Circular imports (module A imports B, B imports A)
- ❌ Shadowing module names (naming a file `random.py` shadows the real module)
- ❌ Not using `__init__.py` in package directories
- ❌ Using `from module import *` (unclear what you're importing)

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
