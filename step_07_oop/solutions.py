# Solutions: Step 6 - OOP

print("=" * 50)
print("SOLUTION 1: Car Class")
print("=" * 50)

class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
    
    def start(self):
        print(f"{self.make} {self.model} is starting...")
    
    def stop(self):
        print(f"{self.make} {self.model} is stopping...")
    
    def honk(self):
        print("Beep! Beep!")

car = Car("Toyota", "Camry", 2020)
car.start()
car.honk()
car.stop()

print("\n" + "=" * 50)
print("SOLUTION 2: Rectangle Class")
print("=" * 50)

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

rect = Rectangle(5, 10)
print(f"Area: {rect.area()}")
print(f"Perimeter: {rect.perimeter()}")

print("\n" + "=" * 50)
print("SOLUTION 3: Shape Inheritance")
print("=" * 50)

import math

class Shape:
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return math.pi * self.radius ** 2

class Square(Shape):
    def __init__(self, side):
        self.side = side
    
    def area(self):
        return self.side ** 2

circle = Circle(5)
square = Square(4)
print(f"Circle area: {circle.area():.2f}")
print(f"Square area: {square.area()}")

print("\n" + "=" * 50)
print("SOLUTION 4: Student Class")
print("=" * 50)

class Student:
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

student = Student("Alice", "S001")
student.add_grade(85)
student.add_grade(90)
student.add_grade(88)
print(f"Average: {student.average():.2f}")

print("\n" + "=" * 50)
print("SOLUTION 5: Library System")
print("=" * 50)

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn

class Library:
    def __init__(self):
        self.books = []
    
    def add_book(self, book):
        self.books.append(book)
    
    def find_book(self, title):
        for book in self.books:
            if book.title == title:
                return book
        return None

lib = Library()
lib.add_book(Book("Python 101", "John Doe", "123"))
found = lib.find_book("Python 101")
if found:
    print(f"Found: {found.title}")

print("\n" + "=" * 50)
print("SOLUTION 6: Employee Hierarchy")
print("=" * 50)

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

class Developer(Employee):
    def __init__(self, name, salary, languages):
        super().__init__(name, salary)
        self.languages = languages

manager = Manager("Alice", 100000, 5)
dev = Developer("Bob", 80000, ["Python", "JavaScript"])
print(f"Manager: {manager.name}, manages {manager.team_size} people")
print(f"Developer: {dev.name}, knows {dev.languages}")
