# Solutions: Step 19 - Black Code Formatter

print("=" * 50)
print("SOLUTION 1: Format Unstructured Code")
print("=" * 50)

def messy(a, b, c):
    return (a + b) * c if a > 0 else 0

print("✓ Function formatted")

print("\n" + "=" * 50)
print("SOLUTION 2: Format Complex Dictionaries")
print("=" * 50)

config = {
    "database": {
        "host": "localhost",
        "port": 5432,
        "credentials": {"user": "admin", "password": "secret"},
    },
    "api": {
        "endpoint": "https://api.example.com",
        "timeout": 30,
        "retries": 3,
    },
}

print("✓ Dictionary formatted")

print("\n" + "=" * 50)
print("SOLUTION 3: Format Long Strings")
print("=" * 50)

message_1 = (
    "This is a very long string that exceeds the Black "
    "line length limit and needs to be split"
)

message_2 = (
    "Another long message that demonstrates how Black "
    "handles string formatting for better readability"
)

print("✓ Strings formatted")

print("\n" + "=" * 50)
print("SOLUTION 4: Format Classes")
print("=" * 50)

class DataProcessor:
    def __init__(self, name, config, verbose=False):
        self.name = name
        self.config = config
        self.verbose = verbose

    def process(self, data):
        if self.verbose:
            print(f"Processing: {data}")
        return {"result": data, "processor": self.name}

    def get_status(self):
        return {
            "name": self.name,
            "configured": bool(self.config),
            "verbose": self.verbose,
        }

print("✓ Class formatted")

print("\n" + "=" * 50)
print("SOLUTION 5: Format Function Definitions")
print("=" * 50)

def complex_function(
    param_one,
    param_two,
    param_three,
    optional_param_one="default",
    optional_param_two=None,
):
    result = {
        "param_one": param_one,
        "param_two": param_two,
        "param_three": param_three,
        "optional_one": optional_param_one,
    }
    return result

print("✓ Function parameters formatted")

print("\n" + "=" * 50)
print("SOLUTION 6: pyproject.toml Configuration")
print("=" * 50)

config_content = """[tool.black]
line-length = 88
target-version = ['py38', 'py39', 'py310']
exclude = '''
/(
    \\.git
  | \\.venv
  | build
  | dist
  | __pycache__
)/
'''"""

print("✓ Configuration file content created")
print(config_content)

print("\n" + "=" * 50)
print("SOLUTION 7: Formatted Module")
print("=" * 50)

import json
import sys
from datetime import datetime
from typing import Dict, List

class Logger:
    def __init__(self, name: str):
        self.name = name
        self.messages: List[str] = []

    def log(self, message: str, level: str = "INFO") -> None:
        timestamp = datetime.now().isoformat()
        log_entry = {
            "timestamp": timestamp,
            "level": level,
            "message": message,
        }
        self.messages.append(json.dumps(log_entry))

    def get_logs(self) -> List[str]:
        return self.messages

print("✓ Module formatted according to Black standards")

print("\n" + "=" * 50)
print("SOLUTION 8: Pre-commit Configuration")
print("=" * 50)

precommit_config = """repos:
  - repo: https://github.com/psf/black
    rev: 23.1.0
    hooks:
      - id: black
        language_version: python3
        args:
          - --line-length=88
  
  - repo: https://github.com/PyCQA/flake8
    rev: 5.0.4
    hooks:
      - id: flake8
"""

print("✓ Pre-commit configuration created")
print(precommit_config)

print("\n" + "=" * 50)
print("All solutions completed")
print("=" * 50)
