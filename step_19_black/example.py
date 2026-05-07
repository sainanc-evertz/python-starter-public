# Example: Black Code Formatter

print("=== EXAMPLE 1: BASIC FORMATTING ===\n")

# Before Black
code_before_1 = "def add(a,b): return a+b"

# After Black
def add(a, b):
    return a + b

print("✓ Simple function formatted")

print("\n=== EXAMPLE 2: DICTIONARY FORMATTING ===\n")

# Before Black
config_before = {'name':'app','version':'1.0','debug':True,'database':{'host':'localhost','port':5432}}

# After Black
config = {
    "name": "app",
    "version": "1.0",
    "debug": True,
    "database": {"host": "localhost", "port": 5432},
}

print("✓ Dictionary formatted")

print("\n=== EXAMPLE 3: LIST FORMATTING ===\n")

# Before Black
items_before = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]

# After Black
items = [
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
]

print("✓ List formatted")

print("\n=== EXAMPLE 4: FUNCTION DEFINITIONS ===\n")

# Before Black
def process(input_data,process_type='default',verbose=False,output_format='json'): 
    result={'input':input_data,'type':process_type,'verbose':verbose}
    return result

# After Black
def process(
    input_data, process_type="default", verbose=False, output_format="json"
):
    result = {"input": input_data, "type": process_type, "verbose": verbose}
    return result

print("✓ Function definition formatted")

print("\n=== EXAMPLE 5: STRING FORMATTING ===\n")

# Before Black
message = "This is a very long string that should be broken up into multiple lines because it exceeds the line length limit"

# After Black
message = (
    "This is a very long string that should be broken up into "
    "multiple lines because it exceeds the line length limit"
)

print("✓ String formatted")

print("\n=== EXAMPLE 6: CLASS FORMATTING ===\n")

# Before Black
class User:
    def __init__(self,name,email,age):
        self.name=name
        self.email=email
        self.age=age
    def get_info(self):return f"{self.name} ({self.email})"

# After Black
class User:
    def __init__(self, name, email, age):
        self.name = name
        self.email = email
        self.age = age

    def get_info(self):
        return f"{self.name} ({self.email})"

print("✓ Class formatted")

print("\n=== EXAMPLE 7: CONDITIONAL FORMATTING ===\n")

# Before Black
x, y, z = 5, 8, 5
if(x>0 and y<10 and z==5):print("condition met")
elif(x<0 or y>100):print("other condition")
else:print("default")

# After Black
if x > 0 and y < 10 and z == 5:
    print("condition met")
elif x < 0 or y > 100:
    print("other condition")
else:
    print("default")

print("✓ Conditionals formatted")

print("\n=== EXAMPLE 8: IMPORT FORMATTING ===\n")

# Before Black
from os import path,listdir,getcwd
import sys,json,re
import typing

# After Black
import json
import re
import sys
from os import getcwd, listdir, path

import typing

print("✓ Imports formatted")

print("\n=== All examples completed ===")
