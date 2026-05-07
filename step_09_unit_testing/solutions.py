# Solutions: Step 9 - Unit Testing

import unittest

print("=" * 50)
print("SOLUTION 1: Calculator Class Tests")
print("=" * 50)

class Calculator:
    def add(self, a, b):
        return a + b
    
    def subtract(self, a, b):
        return a - b
    
    def multiply(self, a, b):
        return a * b
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()
    
    def test_add(self):
        self.assertEqual(self.calc.add(5, 3), 8)
        self.assertEqual(self.calc.add(-1, 1), 0)
    
    def test_subtract(self):
        self.assertEqual(self.calc.subtract(10, 3), 7)
        self.assertEqual(self.calc.subtract(0, 5), -5)
    
    def test_multiply(self):
        self.assertEqual(self.calc.multiply(4, 5), 20)
        self.assertEqual(self.calc.multiply(-2, 3), -6)
    
    def test_divide(self):
        self.assertEqual(self.calc.divide(10, 2), 5)
        self.assertEqual(self.calc.divide(7, 2), 3.5)
    
    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calc.divide(10, 0)

print("TestCalculator created with 5 test methods\n")

print("=" * 50)
print("SOLUTION 2: String Functions Tests")
print("=" * 50)

def reverse(s):
    return s[::-1]

def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]

def count_vowels(s):
    return sum(1 for c in s.lower() if c in 'aeiou')

class TestStringFunctions(unittest.TestCase):
    def test_reverse_normal(self):
        self.assertEqual(reverse("hello"), "olleh")
        self.assertEqual(reverse("python"), "nohtyp")
    
    def test_reverse_empty(self):
        self.assertEqual(reverse(""), "")
    
    def test_reverse_single(self):
        self.assertEqual(reverse("a"), "a")
    
    def test_palindrome_true(self):
        self.assertTrue(is_palindrome("racecar"))
        self.assertTrue(is_palindrome("level"))
    
    def test_palindrome_false(self):
        self.assertFalse(is_palindrome("hello"))
        self.assertFalse(is_palindrome("python"))
    
    def test_palindrome_ignore_spaces(self):
        self.assertTrue(is_palindrome("A man a plan a canal Panama"))
    
    def test_count_vowels_normal(self):
        self.assertEqual(count_vowels("hello"), 2)
        self.assertEqual(count_vowels("aeiou"), 5)
    
    def test_count_vowels_none(self):
        self.assertEqual(count_vowels("xyz"), 0)
    
    def test_count_vowels_uppercase(self):
        self.assertEqual(count_vowels("HELLO"), 2)

print("TestStringFunctions created with 9 test methods\n")

print("=" * 50)
print("SOLUTION 3: Bank Account Tests")
print("=" * 50)

class BankAccount:
    def __init__(self, initial_balance=0):
        self.balance = initial_balance
    
    def deposit(self, amount):
        if amount < 0:
            raise ValueError("Cannot deposit negative amount")
        self.balance += amount
    
    def withdraw(self, amount):
        if amount < 0:
            raise ValueError("Cannot withdraw negative amount")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
    
    def get_balance(self):
        return self.balance

class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.account = BankAccount(1000)
    
    def tearDown(self):
        self.account = None
    
    def test_initial_balance(self):
        self.assertEqual(self.account.get_balance(), 1000)
    
    def test_deposit(self):
        self.account.deposit(500)
        self.assertEqual(self.account.get_balance(), 1500)
    
    def test_withdraw(self):
        self.account.withdraw(200)
        self.assertEqual(self.account.get_balance(), 800)
    
    def test_withdraw_insufficient_funds(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(2000)
    
    def test_deposit_negative(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-100)

print("TestBankAccount created with setUp and tearDown\n")

print("=" * 50)
print("SOLUTION 4: Edge Cases")
print("=" * 50)

def find_min_max(lst):
    if not lst:
        raise ValueError("Cannot find min/max of empty list")
    return min(lst), max(lst)

class TestMinMax(unittest.TestCase):
    def test_normal_list(self):
        min_val, max_val = find_min_max([3, 1, 4, 1, 5, 9])
        self.assertEqual(min_val, 1)
        self.assertEqual(max_val, 9)
    
    def test_single_element(self):
        min_val, max_val = find_min_max([5])
        self.assertEqual(min_val, 5)
        self.assertEqual(max_val, 5)
    
    def test_negative_numbers(self):
        min_val, max_val = find_min_max([-5, -1, -10, 0])
        self.assertEqual(min_val, -10)
        self.assertEqual(max_val, 0)
    
    def test_empty_list(self):
        with self.assertRaises(ValueError):
            find_min_max([])

print("TestMinMax created with edge cases\n")

print("=" * 50)
print("SOLUTION 5: Exception Testing")
print("=" * 50)

def validate_age(age):
    if not isinstance(age, int):
        raise TypeError("Age must be an integer")
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age > 150:
        raise ValueError("Age cannot exceed 150")
    return True

class TestAgeValidation(unittest.TestCase):
    def test_valid_age(self):
        self.assertTrue(validate_age(25))
        self.assertTrue(validate_age(0))
        self.assertTrue(validate_age(150))
    
    def test_negative_age(self):
        with self.assertRaises(ValueError):
            validate_age(-5)
    
    def test_age_too_high(self):
        with self.assertRaises(ValueError):
            validate_age(200)
    
    def test_non_integer_age(self):
        with self.assertRaises(TypeError):
            validate_age(25.5)

print("TestAgeValidation created with exception checks\n")

if __name__ == '__main__':
    unittest.main(verbosity=2)
