# Step 19: Black Code Formatter

## 🎯 What You'll Learn
- Automatic code formatting with Black
- Configuration and setup
- Integrating Black with editors
- Code style consistency
- Pre-commit hooks with Black
- Professional code standards

## 📚 Key Concepts

### What is Black?
Black is an opinionated Python code formatter:
- Automatic code formatting
- Zero configuration needed
- Deterministic output (same input = same output)
- PEP 8 compliant
- Integrates with editors and CI/CD
- Enforces consistent style across projects

### Basic Usage
```bash
# Format a file
black script.py

# Format a directory
black src/

# Check formatting without changing files
black --check script.py

# Show diff
black --diff script.py

# Line length
black --line-length 100 script.py

# Exclude files
black --exclude "venv|tests" src/
```

### Configuration
Create `pyproject.toml`:
```toml
[tool.black]
line-length = 100
target-version = ['py38']
exclude = '''
/(
    \.git
  | \.venv
  | build
  | dist
)/
'''
```

### Code Examples

Before Black:
```python
def function(a,b,c): return a+b+c
x={1:'one',2:'two',3:'three',4:'four',5:'five',6:'six',7:'seven'}
if(x>0):print("positive")
```

After Black:
```python
def function(a, b, c):
    return a + b + c

x = {
    1: "one",
    2: "two",
    3: "three",
    4: "four",
    5: "five",
    6: "six",
    7: "seven",
}
if x > 0:
    print("positive")
```

### Pre-commit Integration
`.pre-commit-config.yaml`:
```yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.1.0
    hooks:
      - id: black
        language_version: python3
```

## Installation
```bash
pip install black
```

## 🔑 Key Takeaways
1. ✅ Black enforces consistent code style
2. ✅ Zero configuration needed (opinionated)
3. ✅ Reduces style discussions in code reviews
4. ✅ Easy integration with CI/CD
5. ✅ Works with git pre-commit hooks
6. ✅ Industry standard in Python projects

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
