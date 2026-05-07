# Step 4: Data Structures

## 🎯 What You'll Learn
- Working with Lists (ordered, mutable collections)
- Working with Tuples (ordered, immutable collections)
- Working with Dictionaries (key-value pairs)
- Working with Sets (unique values, unordered)
- String manipulation and methods

## 📚 Key Concepts

### Lists
A list is an ordered collection of items that can be changed.

```python
fruits = ["apple", "banana", "cherry"]
print(fruits[0])        # Access: apple
fruits.append("date")   # Add item
fruits.remove("banana") # Remove item
print(len(fruits))      # Length: 3
```

**Common List Methods:**
- `append()` - Add item to end
- `remove()` - Remove first occurrence of item
- `pop()` - Remove and return item at index
- `sort()` - Sort the list
- `reverse()` - Reverse the list
- `index()` - Find index of item

### Tuples
Like lists but immutable (can't be changed after creation). Faster and safer.

```python
point = (10, 20)
print(point[0])  # Access: 10
# point[0] = 15  # This would cause an error!

for value in point:
    print(value)
```

### Dictionaries
Collections of key-value pairs, like a real dictionary.

```python
person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}

print(person["name"])      # Access: Alice
person["age"] = 26         # Update
person["job"] = "Engineer" # Add new key
del person["city"]         # Delete key

for key, value in person.items():
    print(f"{key}: {value}")
```

**Common Dictionary Methods:**
- `keys()` - Get all keys
- `values()` - Get all values
- `items()` - Get key-value pairs
- `get()` - Get value with default fallback

### Sets
Unordered collections of unique values.

```python
numbers = {1, 2, 3, 2, 1}  # Duplicates removed
print(numbers)  # {1, 2, 3}
numbers.add(4)
numbers.remove(1)

# Set operations
set1 = {1, 2, 3}
set2 = {3, 4, 5}
print(set1 | set2)  # Union: {1, 2, 3, 4, 5}
print(set1 & set2)  # Intersection: {3}
```

### String Methods
Strings are immutable sequences of characters.

```python
text = "hello world"
print(text.upper())        # HELLO WORLD
print(text.capitalize())   # Hello world
print(text.split())        # ['hello', 'world']
print(text.replace("world", "python"))  # hello python
print(text.startswith("hello"))  # True
```

## 🔑 Key Takeaways
1. ✅ Lists are mutable; tuples are immutable
2. ✅ Dictionaries use keys to access values
3. ✅ Sets contain only unique values
4. ✅ All sequences support indexing and slicing
5. ✅ Strings have useful built-in methods

## 💾 Common Mistakes to Avoid
- ❌ Trying to modify a tuple (it's immutable!)
- ❌ Accessing non-existent dictionary keys (use `get()` instead)
- ❌ Forgetting dictionaries are unordered (use lists if order matters)
- ❌ Index out of range errors

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises