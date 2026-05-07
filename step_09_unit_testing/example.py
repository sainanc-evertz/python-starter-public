# Example: Unit Testing

import unittest

print("=== SIMPLE FUNCTION TO TEST ===\n")

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

print("=== BASIC UNIT TEST ===\n")

class TestMath(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 2), 4)
        self.assertEqual(add(-1, 1), 0)
        self.assertEqual(add(0, 0), 0)
    
    def test_subtract(self):
        self.assertEqual(subtract(5, 3), 2)
        self.assertEqual(subtract(0, 5), -5)
    
    def test_multiply(self):
        self.assertEqual(multiply(3, 4), 12)
        self.assertEqual(multiply(-2, 3), -6)
    
    def test_divide(self):
        self.assertEqual(divide(10, 2), 5)
        self.assertEqual(divide(7, 2), 3.5)
    
    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

print("=== TEST SETUP AND TEARDOWN ===\n")

class TestList(unittest.TestCase):
    def setUp(self):
        """Run before each test"""
        self.my_list = [1, 2, 3, 4, 5]
        print(f"  setUp: Created list {self.my_list}")
    
    def tearDown(self):
        """Run after each test"""
        self.my_list = None
        print("  tearDown: Cleaned up")
    
    def test_length(self):
        self.assertEqual(len(self.my_list), 5)
    
    def test_append(self):
        self.my_list.append(6)
        self.assertEqual(len(self.my_list), 6)
    
    def test_contains(self):
        self.assertIn(3, self.my_list)
        self.assertNotIn(10, self.my_list)

print("=== STRING TESTS ===\n")

class TestString(unittest.TestCase):
    def test_uppercase(self):
        self.assertEqual("hello".upper(), "HELLO")
    
    def test_lowercase(self):
        self.assertEqual("HELLO".lower(), "hello")
    
    def test_startswith(self):
        self.assertTrue("hello".startswith("he"))
        self.assertFalse("hello".startswith("lo"))
    
    def test_split(self):
        result = "hello,world".split(",")
        self.assertEqual(result, ["hello", "world"])

print("=== TESTING EXCEPTIONS ===\n")

def get_item(lst, index):
    if index < 0 or index >= len(lst):
        raise IndexError("Index out of range")
    return lst[index]

class TestExceptions(unittest.TestCase):
    def test_valid_index(self):
        result = get_item([1, 2, 3], 1)
        self.assertEqual(result, 2)
    
    def test_negative_index(self):
        with self.assertRaises(IndexError):
            get_item([1, 2, 3], -1)
    
    def test_index_too_large(self):
        with self.assertRaises(IndexError):
            get_item([1, 2, 3], 10)

print("=== TESTING EDGE CASES ===\n")

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

class TestPrime(unittest.TestCase):
    def test_small_primes(self):
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(3))
        self.assertTrue(is_prime(5))
        self.assertTrue(is_prime(7))
    
    def test_non_primes(self):
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(4))
        self.assertFalse(is_prime(6))
    
    def test_negative_numbers(self):
        self.assertFalse(is_prime(-5))
        self.assertFalse(is_prime(-1))
    
    def test_large_primes(self):
        self.assertTrue(is_prime(97))
        self.assertTrue(is_prime(101))

# Run the tests
if __name__ == '__main__':
    unittest.main(verbosity=2)
