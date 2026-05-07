# Example: pytest Testing Framework

import pytest
from unittest.mock import Mock

print("=== EXAMPLE 1: BASIC TESTS ===\n")

def test_addition():
    assert 2 + 2 == 4
    print("✓ Addition test passed")

def test_string_upper():
    assert "hello".upper() == "HELLO"
    print("✓ String test passed")

def test_list_length():
    assert len([1, 2, 3]) == 3
    print("✓ List length test passed")

print("=== EXAMPLE 2: FIXTURES ===\n")

@pytest.fixture
def sample_list():
    return [1, 2, 3, 4, 5]

def test_fixture_sum(sample_list):
    assert sum(sample_list) == 15
    print("✓ Fixture sum test passed")

print("=== EXAMPLE 3: PARAMETRIZED TESTS ===\n")

@pytest.mark.parametrize("input,expected", [
    (2, 4),
    (3, 9),
    (4, 16),
    (5, 25)
])
def test_square(input, expected):
    assert input ** 2 == expected
    print(f"✓ Square test ({input}² = {expected}) passed")

print("=== EXAMPLE 4: PARAMETRIZED WITH NAMES ===\n")

@pytest.mark.parametrize("name,age,valid", [
    ("Alice", 25, True),
    ("Bob", 17, False),
    ("Charlie", 30, True)
])
def test_age_validation(name, age, valid):
    is_valid = age >= 18
    assert is_valid == valid
    print(f"✓ Age validation for {name} (age {age}): {valid}")

print("=== EXAMPLE 5: EXCEPTION TESTING ===\n")

def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        1 / 0
    print("✓ Exception test passed")

def test_value_error():
    with pytest.raises(ValueError):
        int("not a number")
    print("✓ ValueError test passed")

print("=== EXAMPLE 6: MOCKING ===\n")

def test_mock_function():
    mock_func = Mock(return_value=42)
    result = mock_func()
    assert result == 42
    print("✓ Mock test passed")

def test_mock_with_args():
    mock_func = Mock(return_value="success")
    mock_func("arg1", key="value")
    assert mock_func.called
    print("✓ Mock with args test passed")

print("=== EXAMPLE 7: SETUP AND TEARDOWN ===\n")

class TestClass:
    def setup_method(self):
        self.data = [1, 2, 3]
        print("  Setup: Created data list")
    
    def teardown_method(self):
        self.data = None
        print("  Teardown: Cleaned up data")
    
    def test_data_length(self):
        assert len(self.data) == 3
        print("✓ Data length test passed")

print("=== EXAMPLE 8: CUSTOM ASSERTIONS ===\n")

def test_custom_assertion():
    result = "hello world"
    assert "hello" in result
    assert len(result) == 11
    assert result.startswith("hello")
    print("✓ Custom assertions passed")

print("\n=== All examples completed ===")
