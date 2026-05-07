"""Tests for Step 5 - Data Structures"""


def test_list_operations():
    """Test basic list operations"""
    numbers = [3, 1, 4, 1, 5]
    numbers.append(9)
    assert 9 in numbers
    numbers.remove(1)
    assert numbers.count(1) == 1
    numbers.sort()
    assert numbers == [1, 3, 4, 5, 9]


def test_dictionary_manipulation():
    """Test dictionary operations"""
    student = {"name": "Alice", "age": 25, "grade": "A"}
    student["email"] = "alice@example.com"
    assert student["email"] == "alice@example.com"
    student["age"] = 26
    assert student["age"] == 26
    assert "name" in student


def test_tuple_unpacking():
    """Test tuple unpacking"""
    info = ("Bob", 30, "New York")
    name, age, city = info
    assert name == "Bob"
    assert age == 30
    assert city == "New York"


def test_set_operations():
    """Test set operations"""
    set1 = {1, 2, 3, 4}
    set2 = {3, 4, 5, 6}
    union = set1 | set2
    assert union == {1, 2, 3, 4, 5, 6}
    intersection = set1 & set2
    assert intersection == {3, 4}
    difference = set1 - set2
    assert difference == {1, 2}


def test_list_of_dictionaries():
    """Test list containing dictionaries"""
    people = [
        {"name": "Alice", "age": 25},
        {"name": "Bob", "age": 30},
        {"name": "Charlie", "age": 28}
    ]
    assert len(people) == 3
    assert people[0]["name"] == "Alice"
    assert people[1]["age"] == 30


def test_nested_data():
    """Test nested data structures"""
    book = {
        "title": "Python Basics",
        "author": "John Doe",
        "pages": 350,
        "chapters": ["Intro", "Variables", "Functions", "OOP"]
    }
    assert book["title"] == "Python Basics"
    assert book["chapters"][0] == "Intro"
    assert len(book["chapters"]) == 4
