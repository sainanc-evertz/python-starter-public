# Step 9: Unit Testing

## 🎯 What You'll Learn
- Writing and running unit tests
- Using the unittest framework
- Assertions and test structure
- Test discovery and organization
- Mocking and fixtures
- Test coverage

## 📚 Key Concepts

### What is Unit Testing?
Unit testing is the practice of testing individual functions or methods to ensure they work correctly. A unit test:
- Tests one small piece of code
- Is fast and independent
- Can be run automatically
- Should pass or fail consistently

### Simple Test Example
```python
import unittest

class TestCalculator(unittest.TestCase):
    def test_addition(self):
        result = 2 + 2
        self.assertEqual(result, 4)
    
    def test_subtraction(self):
        result = 5 - 3
        self.assertEqual(result, 2)

if __name__ == '__main__':
    unittest.main()
```

### Common Assertions
```python
self.assertEqual(a, b)           # a == b
self.assertNotEqual(a, b)        # a != b
self.assertTrue(x)               # x is True
self.assertFalse(x)              # x is False
self.assertIn(a, b)              # a in b
self.assertNotIn(a, b)           # a not in b
self.assertIsNone(x)             # x is None
self.assertIsNotNone(x)          # x is not None
self.assertRaises(Exception)     # raises exception
```

### Test Organization
```python
class TestMath(unittest.TestCase):
    def setUp(self):
        # Runs before each test
        self.calculator = Calculator()
    
    def tearDown(self):
        # Runs after each test
        self.calculator = None
    
    def test_add(self):
        # Test the add method
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
```

### Testing Exceptions
```python
def test_division_by_zero(self):
    with self.assertRaises(ZeroDivisionError):
        result = 10 / 0
```

### Running Tests
```bash
# Run all tests in current directory
python -m unittest discover

# Run specific test file
python -m unittest test_calculator

# Run specific test class
python -m unittest test_calculator.TestCalculator

# Run specific test method
python -m unittest test_calculator.TestCalculator.test_add

# Verbose mode
python -m unittest discover -v
```

## Why Unit Testing?

✅ **Catch Bugs Early** - Find errors before deployment  
✅ **Prevent Regressions** - Ensure changes don't break existing code  
✅ **Documentation** - Tests show how code should be used  
✅ **Confidence** - Know your code works  
✅ **Maintainability** - Easier to refactor with tests  
✅ **Design** - Forces you to write testable code  

## Best Practices

1. **One assertion per test** (usually)
2. **Descriptive test names** - Test names should describe what they test
3. **Test both success and failure** - Test normal cases and edge cases
4. **Keep tests independent** - Don't depend on other tests
5. **Test edge cases** - Empty inputs, negative numbers, None, etc.
6. **Don't test library code** - Test your code, not Python's

## Example: Testing a Function

```python
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

class TestPrime(unittest.TestCase):
    def test_prime_numbers(self):
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(3))
        self.assertTrue(is_prime(5))
    
    def test_non_prime_numbers(self):
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))
        self.assertFalse(is_prime(4))
    
    def test_negative_numbers(self):
        self.assertFalse(is_prime(-5))
```

## 🔑 Key Takeaways
1. ✅ Unit tests verify code works correctly
2. ✅ Use unittest.TestCase for test classes
3. ✅ Assertions check expected results
4. ✅ setUp/tearDown for test preparation
5. ✅ Run tests with unittest discover
6. ✅ Test edge cases and exceptions

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
