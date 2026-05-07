# Example: Virtual Environments and pip
# This file demonstrates how to use virtual environments

# COMMANDS TO RUN IN TERMINAL:

# Create virtual environment:
# python3 -m venv venv

# Activate (macOS/Linux):
# source venv/bin/activate

# Activate (Windows):
# venv\Scripts\activate

# Install packages:
# pip install requests numpy pandas

# Create requirements file:
# pip freeze > requirements.txt

# Install from requirements:
# pip install -r requirements.txt

# Deactivate:
# deactivate

# Check installed packages:
# pip list

# Show specific package info:
# pip show requests

print("Virtual environments keep project dependencies isolated!")
print("Each project can have different versions of packages.")
print("This prevents conflicts between projects.")
