# Step 18: pytest Testing Framework

## 🎯 What You'll Learn
- Using pytest for advanced testing
- Fixtures and setup/teardown
- Parametrized tests
- Mocking and patching
- Test discovery and organization
- Best practices for testing

## 📚 Key Concepts

### What is pytest?
pytest is a powerful testing framework that makes writing and organizing tests easier than unittest:
- Simpler syntax with plain assert statements
- Fixtures for setup/teardown
- Parametrized tests for multiple inputs
- Better error reporting
- Plugin system for extensions

### Basic Test
```python
def test_addition():
    assert 2 + 2 == 4

def test_string():
    assert "hello".upper() == "HELLO"
```

### Fixtures
```python
import pytest

@pytest.fixture
def sample_data():
    return {"name": "Alice", "age": 30}

def test_with_fixture(sample_data):
    assert sample_data["name"] == "Alice"
```

### Parametrized Tests
```python
@pytest.mark.parametrize("input,expected", [
    (2, 4),
    (3, 9),
    (4, 16)
])
def test_square(input, expected):
    assert input ** 2 == expected
```

### Mocking
```python
from unittest.mock import Mock

def test_with_mock():
    mock_func = Mock(return_value=42)
    assert mock_func() == 42
    mock_func.assert_called_once()
```

### Markers
```python
@pytest.mark.slow
def test_slow_operation():
    # Skip with: pytest -m "not slow"
    pass

@pytest.mark.skip(reason="Not implemented")
def test_future_feature():
    pass
```

## Running Tests

```bash
# Run all tests
pytest

# Run specific file
pytest test_file.py

# Run specific test
pytest test_file.py::test_function

# Verbose output
pytest -v

# Show print statements
pytest -s

# Run only marked tests
pytest -m "slow"

# Stop on first failure
pytest -x

# Show local variables on failure
pytest -l
```

## 🔑 Key Takeaways
1. ✅ pytest is simpler than unittest
2. ✅ Fixtures provide flexible setup/teardown
3. ✅ Parametrized tests reduce code duplication
4. ✅ Better error messages and reporting
5. ✅ Powerful plugin ecosystem
6. ✅ Easy to organize test structure

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
