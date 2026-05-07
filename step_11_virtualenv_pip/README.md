# Step 9: Virtual Environments and pip

## 🎯 What You'll Learn
- Why virtual environments are important
- Creating and activating virtual environments
- Installing packages with pip
- Managing dependencies with requirements.txt
- Best practices for project structure

## 📚 Key Concepts

### What is a Virtual Environment?
A virtual environment is an isolated Python installation for each project. It allows different projects to have different package versions without conflicts.

### Creating a Virtual Environment

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

You'll know it's activated when you see `(venv)` in your terminal.

### Installing Packages with pip
```bash
# Install a package
pip install requests

# Install a specific version
pip install requests==2.28.1

# Install multiple packages
pip install requests numpy pandas

# Upgrade a package
pip install --upgrade requests
```

### The requirements.txt File
This file lists all dependencies for your project.

```txt
requests==2.28.1
numpy>=1.21.0
pandas
matplotlib>=3.5.0
```

**Creating requirements.txt:**
```bash
# First, install packages you need
pip install requests numpy pandas

# Then, save them to requirements.txt
pip freeze > requirements.txt

# On a new computer, install all packages
pip install -r requirements.txt
```

### Best Practices
1. **Always use virtual environments** - One per project
2. **Keep requirements.txt updated** - After installing new packages, run `pip freeze > requirements.txt`
3. **Commit requirements.txt to version control** - So team members can replicate your environment
4. **Deactivate when done** - Type `deactivate` to exit the virtual environment

### Typical Project Structure
```
my_project/
    venv/                 # Virtual environment (don't commit!)
    src/
        main.py
        utils.py
    data/
        input.csv
    requirements.txt      # Commit this!
    README.md
    .gitignore            # Include venv/ and __pycache__/
```

### .gitignore Template
```
# Virtual environment
venv/
env/
ENV/

# Python cache
__pycache__/
*.pyc
*.pyo

# IDE
.vscode/
.idea/
*.swp

# OS
.DS_Store
Thumbs.db
```

## 🔑 Key Takeaways
1. ✅ Create a virtual environment for each project
2. ✅ Use pip to install packages
3. ✅ Keep requirements.txt updated
4. ✅ Don't commit virtual environment folders
5. ✅ Share requirements.txt, not venv/

## 💾 Common Mistakes to Avoid
- ❌ Installing packages globally instead of in virtual environment
- ❌ Forgetting to activate virtual environment
- ❌ Not updating requirements.txt after installing packages
- ❌ Committing venv/ folder to version control
- ❌ Mixing system Python packages with project packages

## See Also
- `example.py` - Command reference
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
