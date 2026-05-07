# Solutions: Step 18 - pytest Testing Framework

import pytest
from unittest.mock import Mock

print("=" * 50)
print("SOLUTION 1: Calculator Tests")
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

@pytest.fixture
def calc():
    return Calculator()

def test_add(calc):
    assert calc.add(2, 3) == 5
    print("✓ Add test passed")

def test_subtract(calc):
    assert calc.subtract(5, 3) == 2
    print("✓ Subtract test passed")

def test_multiply(calc):
    assert calc.multiply(4, 5) == 20
    print("✓ Multiply test passed")

def test_divide_valid(calc):
    assert calc.divide(10, 2) == 5
    print("✓ Divide test passed")

def test_divide_by_zero(calc):
    with pytest.raises(ValueError):
        calc.divide(10, 0)
    print("✓ Division by zero test passed")

print("\n" + "=" * 50)
print("SOLUTION 2: Parametrized String Tests")
print("=" * 50)

@pytest.mark.parametrize("text,expected_reversed", [
    ("hello", "olleh"),
    ("python", "nohtyp"),
    ("a", "a"),
])
def test_reverse_string(text, expected_reversed):
    assert text[::-1] == expected_reversed
    print(f"✓ Reverse test for '{text}' passed")

@pytest.mark.parametrize("text,expected_length", [
    ("hello", 5),
    ("python", 6),
    ("", 0),
])
def test_string_length(text, expected_length):
    assert len(text) == expected_length
    print(f"✓ Length test for '{text}' passed")

print("\n" + "=" * 50)
print("SOLUTION 3: List Operations Fixture")
print("=" * 50)

@pytest.fixture
def sample_list():
    return [3, 1, 4, 1, 5]

def test_list_append(sample_list):
    sample_list.append(9)
    assert 9 in sample_list
    print("✓ Append test passed")

def test_list_sort(sample_list):
    sorted_list = sorted(sample_list)
    assert sorted_list == [1, 1, 3, 4, 5]
    print("✓ Sort test passed")

print("\n" + "=" * 50)
print("SOLUTION 4: Exception Testing")
print("=" * 50)

def test_invalid_int_conversion():
    with pytest.raises(ValueError):
        int("not a number")
    print("✓ Invalid conversion test passed")

def test_index_error():
    lst = [1, 2, 3]
    with pytest.raises(IndexError):
        _ = lst[10]
    print("✓ Index error test passed")

print("\n" + "=" * 50)
print("SOLUTION 5: Mock Function Testing")
print("=" * 50)

def test_mock_api_call():
    mock_api = Mock(return_value={"status": "success"})
    result = mock_api()
    assert result["status"] == "success"
    print("✓ Mock API test passed")

def test_mock_database():
    mock_db = Mock(return_value=[{"id": 1, "name": "Alice"}])
    result = mock_db.query("users")
    assert len(result) == 1
    print("✓ Mock database test passed")

print("\n" + "=" * 50)
print("SOLUTION 6: Data Validation")
print("=" * 50)

@pytest.mark.parametrize("email,valid", [
    ("user@example.com", True),
    ("invalid.email", False),
    ("test@domain.co.uk", True),
])
def test_email_validation(email, valid):
    is_valid = "@" in email and "." in email
    assert is_valid == valid
    print(f"✓ Email validation for '{email}' passed")

print("\n" + "=" * 50)
print("SOLUTION 7: Class Testing with Setup")
print("=" * 50)

class TestDataStore:
    def setup_method(self):
        self.data = {}
        print("  Setup: Initialized data store")
    
    def teardown_method(self):
        self.data.clear()
        print("  Teardown: Cleared data store")
    
    def test_add_data(self):
        self.data["key"] = "value"
        assert self.data["key"] == "value"
        print("✓ Add data test passed")

print("\n" + "=" * 50)
print("SOLUTION 8: Test Markers")
print("=" * 50)

@pytest.mark.skip(reason="Not implemented yet")
def test_future_feature():
    pass

@pytest.mark.xfail(reason="Known issue")
def test_known_failure():
    assert True

print("✓ Marker tests defined")

print("\n" + "=" * 50)
print("All solutions completed")
print("=" * 50)
