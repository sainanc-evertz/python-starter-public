# Step 5: File Input/Output

## 🎯 What You'll Learn
- Reading from files
- Writing to files
- Appending to files
- Working with different file modes
- Best practices with the `with` statement

## 📚 Key Concepts

### Opening and Reading Files
Use the `open()` function to work with files.

```python
# Read entire file
with open("myfile.txt", "r") as file:
    content = file.read()
    print(content)

# Read line by line
with open("myfile.txt", "r") as file:
    for line in file:
        print(line.strip())  # strip() removes newline

# Read all lines into a list
with open("myfile.txt", "r") as file:
    lines = file.readlines()
```

### File Modes
- `"r"` - Read (default)
- `"w"` - Write (creates new file, overwrites if exists)
- `"a"` - Append (adds to end of file)
- `"x"` - Create (fails if file exists)
- `"r+"` - Read and write

### Writing to Files
```python
# Write to file (creates or overwrites)
with open("output.txt", "w") as file:
    file.write("Hello, World!\n")
    file.write("This is line 2.\n")

# Append to file
with open("output.txt", "a") as file:
    file.write("This is line 3.\n")
```

### Working with CSV Files
```python
import csv

# Reading CSV
with open("data.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# Writing CSV
with open("output.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Age"])
    writer.writerow(["Alice", 25])
    writer.writerow(["Bob", 30])
```

### Working with JSON Files
```python
import json

# Read JSON
with open("data.json", "r") as file:
    data = json.load(file)
    print(data)

# Write JSON
data = {"name": "Alice", "age": 25}
with open("output.json", "w") as file:
    json.dump(data, file, indent=2)
```

## 🔑 Key Takeaways
1. ✅ Always use `with` statement for safe file handling
2. ✅ Choose the correct file mode (r, w, a)
3. ✅ Remember to close files (or use `with`)
4. ✅ Use `strip()` to remove newlines when reading
5. ✅ Python has built-in modules for CSV and JSON

## 💾 Common Mistakes to Avoid
- ❌ Forgetting to close files
- ❌ Using `"w"` when you meant `"a"` (overwrites data!)
- ❌ Not handling file not found errors
- ❌ Mixing text and binary modes inappropriately

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
