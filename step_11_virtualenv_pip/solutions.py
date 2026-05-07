# Solutions: Step 9 - Virtual Environments

print("=" * 50)
print("SOLUTION 1: Create Virtual Environment")
print("=" * 50)
print("$ python3 -m venv venv")
print("$ source venv/bin/activate  # macOS/Linux")
print("$ venv\\Scripts\\activate     # Windows")

print("\n" + "=" * 50)
print("SOLUTION 2: Install Packages")
print("=" * 50)
print("$ pip install requests numpy pandas")
print("$ pip list")

print("\n" + "=" * 50)
print("SOLUTION 3: Generate Requirements")
print("=" * 50)
print("$ pip freeze > requirements.txt")

print("\n" + "=" * 50)
print("SOLUTION 4: Install from Requirements")
print("=" * 50)
print("$ python3 -m venv venv2")
print("$ source venv2/bin/activate")
print("$ pip install -r requirements.txt")

print("\nNow both environments have the same packages!")
