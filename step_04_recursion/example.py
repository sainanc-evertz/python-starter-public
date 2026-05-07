# Example: Recursive Functions

print("=== SIMPLE RECURSION ===\n")

# Basic countdown
def countdown(n):
    if n == 0:
        print("Blastoff!")
    else:
        print(n)
        countdown(n - 1)

countdown(5)

print("\n=== FACTORIAL ===\n")

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print(f"5! = {factorial(5)}")
print(f"0! = {factorial(0)}")

print("\n=== FIBONACCI ===\n")

def fibonacci(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

print("Fibonacci sequence:")
for i in range(8):
    print(fibonacci(i), end=" ")
print()

print("\n=== SUM OF LIST ===\n")

def sum_list(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + sum_list(lst[1:])

numbers = [1, 2, 3, 4, 5]
print(f"Sum of {numbers} = {sum_list(numbers)}")

print("\n=== POWER FUNCTION ===\n")

def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)

print(f"2^5 = {power(2, 5)}")
print(f"3^3 = {power(3, 3)}")

print("\n=== REVERSE STRING ===\n")

def reverse_string(s):
    if len(s) == 0:
        return s
    return reverse_string(s[1:]) + s[0]

text = "hello"
print(f"Reverse of '{text}' = '{reverse_string(text)}'")

print("\n=== BINARY SEARCH ===\n")

def binary_search(lst, target, left, right):
    if left > right:
        return -1
    
    mid = (left + right) // 2
    
    if lst[mid] == target:
        return mid
    elif lst[mid] < target:
        return binary_search(lst, target, mid + 1, right)
    else:
        return binary_search(lst, target, left, mid - 1)

sorted_list = [1, 3, 5, 7, 9, 11, 13]
target = 7
result = binary_search(sorted_list, target, 0, len(sorted_list) - 1)
print(f"Target {target} found at index: {result}")

print("\n=== TREE SUM ===\n")

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def tree_sum(node):
    if node is None:
        return 0
    return node.value + tree_sum(node.left) + tree_sum(node.right)

# Build a simple tree
root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

print(f"Sum of tree: {tree_sum(root)}")

print("\n=== MEMOIZATION (OPTIMIZATION) ===\n")

# Without memoization (slow)
def fib_slow(n):
    if n <= 1:
        return n
    return fib_slow(n - 1) + fib_slow(n - 2)

# With memoization (fast)
def fib_fast(n, memo=None):
    if memo is None:
        memo = {}
    
    if n in memo:
        return memo[n]
    
    if n <= 1:
        return n
    
    memo[n] = fib_fast(n - 1, memo) + fib_fast(n - 2, memo)
    return memo[n]

import time

# Time the slow version
start = time.time()
result_slow = fib_slow(30)
time_slow = time.time() - start

# Time the fast version
start = time.time()
result_fast = fib_fast(30)
time_fast = time.time() - start

print(f"fib(30) = {result_slow}")
print(f"Slow version: {time_slow:.4f} seconds")
print(f"Fast version (memoized): {time_fast:.4f} seconds")
print(f"Speedup: {time_slow/time_fast:.1f}x faster")
