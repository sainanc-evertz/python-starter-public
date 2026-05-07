"""Tests for Step 3 - Functions"""
import pytest


def calculate(a, b, operation):
    """Simple calculator function"""
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            return "Cannot divide by zero"
        return a / b
    else:
        return "Unknown operation"


def factorial(n):
    """Calculate factorial"""
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def is_prime(num):
    """Check if number is prime"""
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9


def process_list(numbers, operation="sum"):
    """Process a list of numbers"""
    if operation == "sum":
        return sum(numbers)
    elif operation == "average":
        return sum(numbers) / len(numbers)
    elif operation == "max":
        return max(numbers)
    elif operation == "min":
        return min(numbers)


class TestCalculator:
    """Test calculator function"""
    
    def test_add(self):
        assert calculate(5, 3, "add") == 8
    
    def test_subtract(self):
        assert calculate(10, 4, "subtract") == 6
    
    def test_multiply(self):
        assert calculate(6, 7, "multiply") == 42
    
    def test_divide(self):
        assert calculate(15, 3, "divide") == 5
    
    def test_divide_by_zero(self):
        assert calculate(5, 0, "divide") == "Cannot divide by zero"
    
    def test_unknown_operation(self):
        assert calculate(5, 3, "power") == "Unknown operation"


class TestFactorial:
    """Test factorial function"""
    
    def test_factorial_5(self):
        assert factorial(5) == 120
    
    def test_factorial_0(self):
        assert factorial(0) == 1
    
    def test_factorial_1(self):
        assert factorial(1) == 1
    
    def test_factorial_10(self):
        assert factorial(10) == 3628800


class TestPrime:
    """Test prime checking function"""
    
    def test_prime_7(self):
        assert is_prime(7) is True
    
    def test_prime_2(self):
        assert is_prime(2) is True
    
    def test_not_prime_10(self):
        assert is_prime(10) is False
    
    def test_not_prime_1(self):
        assert is_prime(1) is False
    
    def test_not_prime_0(self):
        assert is_prime(0) is False
    
    def test_prime_13(self):
        assert is_prime(13) is True


class TestTemperatureConversion:
    """Test temperature conversion functions"""
    
    def test_celsius_to_fahrenheit_0(self):
        assert celsius_to_fahrenheit(0) == 32
    
    def test_celsius_to_fahrenheit_100(self):
        assert celsius_to_fahrenheit(100) == 212
    
    def test_fahrenheit_to_celsius_32(self):
        assert fahrenheit_to_celsius(32) == 0
    
    def test_fahrenheit_to_celsius_212(self):
        assert fahrenheit_to_celsius(212) == 100


class TestProcessList:
    """Test list processing function"""
    
    def test_sum(self):
        assert process_list([1, 2, 3, 4, 5]) == 15
    
    def test_average(self):
        assert process_list([1, 2, 3, 4, 5], "average") == 3
    
    def test_max(self):
        assert process_list([1, 2, 3, 4, 5], "max") == 5
    
    def test_min(self):
        assert process_list([1, 2, 3, 4, 5], "min") == 1
