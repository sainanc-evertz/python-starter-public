# Step 4: Recursive Operations/Functions

## 🎯 What You'll Learn
- Understanding recursive functions
- Base cases and recursive cases
- Call stacks and how recursion works
- When to use recursion vs loops
- Common recursive algorithms
- Avoiding infinite recursion

## 📚 Key Concepts

### What is Recursion?
A recursive function is a function that calls itself to solve a smaller version of the same problem. Every recursive function needs a **base case** (when to stop) and a **recursive case** (how to call itself).

### Structure of a Recursive Function
```python
def recursive_function(n):
    # Base case: when to stop
    if n == 0:
        return 0
    
    # Recursive case: call itself with a smaller problem
    return n + recursive_function(n - 1)
```

### Simple Example: Factorial
```python
def factorial(n):
    # Base case
    if n == 0 or n == 1:
        return 1
    
    # Recursive case
    return n * factorial(n - 1)

print(factorial(5))  # 5 * 4 * 3 * 2 * 1 = 120
```

### Fibonacci Sequence
```python
def fibonacci(n):
    # Base cases
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    
    # Recursive case
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(6))  # 0, 1, 1, 2, 3, 5, ...
```

### Tree Traversal
```python
def sum_tree(node):
    # Base case: if node is None, return 0
    if node is None:
        return 0
    
    # Recursive case: sum current node + left subtree + right subtree
    return node.value + sum_tree(node.left) + sum_tree(node.right)
```

### How the Call Stack Works
When you call `factorial(3)`:
```
factorial(3)
  └─ 3 * factorial(2)
      └─ 2 * factorial(1)
          └─ 1  [base case]
      └─ returns 2 * 1 = 2
  └─ returns 3 * 2 = 6
```

## Common Recursive Problems

### 1. Sum of List
```python
def sum_list(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + sum_list(lst[1:])
```

### 2. Binary Search
```python
def binary_search(lst, target, left, right):
    if left > right:
        return -1  # not found
    
    mid = (left + right) // 2
    if lst[mid] == target:
        return mid
    elif lst[mid] < target:
        return binary_search(lst, target, mid + 1, right)
    else:
        return binary_search(lst, target, left, mid - 1)
```

### 3. Tree Depth
```python
def max_depth(node):
    if node is None:
        return 0
    
    left_depth = max_depth(node.left)
    right_depth = max_depth(node.right)
    
    return 1 + max(left_depth, right_depth)
```

## ⚠️ Common Mistakes

- ❌ Missing base case (infinite recursion)
- ❌ Base case never reached
- ❌ Not reducing the problem size
- ❌ Stack overflow with deep recursion
- ❌ Using recursion when iteration is better

## 🔑 Key Takeaways
1. ✅ Recursion = function calling itself
2. ✅ Must have a base case
3. ✅ Each call reduces problem size
4. ✅ Useful for trees, graphs, divide-and-conquer
5. ✅ Can be slower than iteration (use memoization)

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
