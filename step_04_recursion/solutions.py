# Solutions: Step 4 - Recursive Operations/Functions

print("=" * 50)
print("SOLUTION 1: Factorial")
print("=" * 50)

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print(f"factorial(5) = {factorial(5)}")
print(f"factorial(10) = {factorial(10)}")
print(f"factorial(0) = {factorial(0)}")

print("\n" + "=" * 50)
print("SOLUTION 2: Sum to N")
print("=" * 50)

def sum_to(n):
    if n == 0:
        return 0
    return n + sum_to(n - 1)

print(f"sum_to(5) = {sum_to(5)}")
print(f"sum_to(10) = {sum_to(10)}")

print("\n" + "=" * 50)
print("SOLUTION 3: Palindrome Checker")
print("=" * 50)

def is_palindrome(s):
    # Remove spaces and convert to lowercase
    s = s.replace(" ", "").lower()
    
    # Base case
    if len(s) <= 1:
        return True
    
    # Check if first and last characters match
    if s[0] != s[-1]:
        return False
    
    # Recursively check the middle
    return is_palindrome(s[1:-1])

print(f"'racecar' is palindrome: {is_palindrome('racecar')}")
print(f"'hello' is palindrome: {is_palindrome('hello')}")
print(f"'A man a plan a canal Panama' is palindrome: {is_palindrome('A man a plan a canal Panama')}")

print("\n" + "=" * 50)
print("SOLUTION 4: Power Function")
print("=" * 50)

def power(base, exponent):
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)

print(f"power(2, 3) = {power(2, 3)}")
print(f"power(3, 4) = {power(3, 4)}")
print(f"power(5, 2) = {power(5, 2)}")

print("\n" + "=" * 50)
print("SOLUTION 5: List Length")
print("=" * 50)

def list_length(lst):
    if len(lst) == 0:
        return 0
    return 1 + list_length(lst[1:])

print(f"list_length([1, 2, 3, 4, 5]) = {list_length([1, 2, 3, 4, 5])}")
print(f"list_length([]) = {list_length([])}")

print("\n" + "=" * 50)
print("SOLUTION 6: Max Value")
print("=" * 50)

def max_in_list(lst):
    if len(lst) == 1:
        return lst[0]
    
    max_rest = max_in_list(lst[1:])
    return max(lst[0], max_rest)

print(f"max_in_list([3, 1, 4, 1, 5, 9]) = {max_in_list([3, 1, 4, 1, 5, 9])}")
print(f"max_in_list([10, 5, 8, 3]) = {max_in_list([10, 5, 8, 3])}")

print("\n" + "=" * 50)
print("SOLUTION 7: Search in List")
print("=" * 50)

def search_in_list(lst, target, index=0):
    if index >= len(lst):
        return -1
    
    if lst[index] == target:
        return index
    
    return search_in_list(lst, target, index + 1)

print(f"search_in_list([1, 2, 3, 4, 5], 3) = {search_in_list([1, 2, 3, 4, 5], 3)}")
print(f"search_in_list([1, 2, 3, 4, 5], 10) = {search_in_list([1, 2, 3, 4, 5], 10)}")

print("\n" + "=" * 50)
print("SOLUTION 8: String Reversal")
print("=" * 50)

def reverse_string(s):
    if len(s) == 0:
        return s
    return reverse_string(s[1:]) + s[0]

print(f"reverse_string('hello') = '{reverse_string('hello')}'")
print(f"reverse_string('python') = '{reverse_string('python')}'")
print(f"reverse_string('a') = '{reverse_string('a')}'")
