"""Tests for Step 7 - OOP"""
import math


class Car:
    """Simple car class"""
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    
    def start(self):
        return f"{self.make} {self.model} is starting..."


class Rectangle:
    """Rectangle class with area and perimeter calculations"""
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)


class Shape:
    """Base shape class"""
    def area(self):
        pass


class Circle(Shape):
    """Circle class"""
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return math.pi * self.radius ** 2


class Square(Shape):
    """Square class"""
    def __init__(self, side):
        self.side = side
    
    def area(self):
        return self.side ** 2


class Student:
    """Student class with grade tracking"""
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.grades = []
    
    def add_grade(self, grade):
        self.grades.append(grade)
    
    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)


class TestCar:
    """Test Car class"""
    
    def test_car_creation(self):
        car = Car("Toyota", "Camry", 2020)
        assert car.make == "Toyota"
        assert car.model == "Camry"
        assert car.year == 2020
    
    def test_car_start(self):
        car = Car("Honda", "Civic", 2021)
        result = car.start()
        assert "Honda" in result
        assert "starting" in result


class TestRectangle:
    """Test Rectangle class"""
    
    def test_rectangle_area(self):
        rect = Rectangle(5, 10)
        assert rect.area() == 50
    
    def test_rectangle_perimeter(self):
        rect = Rectangle(5, 10)
        assert rect.perimeter() == 30
    
    def test_square_area_and_perimeter(self):
        rect = Rectangle(4, 4)
        assert rect.area() == 16
        assert rect.perimeter() == 16


class TestShapes:
    """Test shape inheritance"""
    
    def test_circle_area(self):
        circle = Circle(5)
        expected = math.pi * 25
        assert abs(circle.area() - expected) < 0.001
    
    def test_square_area(self):
        square = Square(4)
        assert square.area() == 16
    
    def test_circle_area_with_radius_1(self):
        circle = Circle(1)
        expected = math.pi
        assert abs(circle.area() - expected) < 0.001


class TestStudent:
    """Test Student class"""
    
    def test_student_creation(self):
        student = Student("Alice", "S001")
        assert student.name == "Alice"
        assert student.student_id == "S001"
        assert student.grades == []
    
    def test_add_grade(self):
        student = Student("Bob", "S002")
        student.add_grade(85)
        assert 85 in student.grades
    
    def test_average_calculation(self):
        student = Student("Charlie", "S003")
        student.add_grade(85)
        student.add_grade(90)
        student.add_grade(88)
        assert abs(student.average() - 87.66666) < 0.01
    
    def test_average_empty_grades(self):
        student = Student("David", "S004")
        assert student.average() == 0
