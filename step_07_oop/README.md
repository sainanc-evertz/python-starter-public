# Step 6: Object-Oriented Programming (OOP)

## 🎯 What You'll Learn
- Creating classes and objects
- Attributes and methods
- The `__init__` constructor
- Inheritance and code reuse
- Encapsulation and best practices

## 📚 Key Concepts

### Classes and Objects
A class is a blueprint for creating objects. An object is an instance of a class.

```python
class Dog:
    def __init__(self, name, age):
        self.name = name  # Attribute
        self.age = age

    def bark(self):  # Method
        print(f"{self.name} says: Woof!")

my_dog = Dog("Buddy", 3)  # Create an object
my_dog.bark()              # Call method
print(my_dog.name)         # Access attribute
```

### The `__init__` Method
This is the constructor - it runs when you create a new object. Use it to initialize attributes.

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.email = None  # Can have default values

person = Person("Alice", 25)
```

### Methods
Functions inside a class. The first parameter is always `self` (refers to the object).

```python
class Calculator:
    def add(self, a, b):
        return a + b
    
    def multiply(self, a, b):
        return a * b

calc = Calculator()
print(calc.add(5, 3))        # Output: 8
print(calc.multiply(5, 3))   # Output: 15
```

### Inheritance
Create new classes based on existing ones. Child classes inherit methods and attributes from parent classes.

```python
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        print(f"{self.name} makes a sound")

class Cat(Animal):  # Cat inherits from Animal
    def speak(self):  # Override the method
        print(f"{self.name} says: Meow!")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} says: Woof!")

cat = Cat("Whiskers")
cat.speak()  # Output: Whiskers says: Meow!

dog = Dog("Rex")
dog.speak()  # Output: Rex says: Woof!
```

### Encapsulation
Hide internal details and only expose what's necessary. Use naming conventions to indicate privacy.

```python
class BankAccount:
    def __init__(self, balance):
        self._balance = balance  # Private by convention
    
    def deposit(self, amount):
        self._balance += amount
    
    def get_balance(self):
        return self._balance

account = BankAccount(1000)
account.deposit(500)
print(account.get_balance())  # Output: 1500
```

## 🔑 Key Takeaways
1. ✅ Classes organize code into reusable objects
2. ✅ `__init__` initializes new objects
3. ✅ Methods are functions inside classes
4. ✅ Inheritance allows code reuse
5. ✅ Use naming conventions to indicate privacy

## 💾 Common Mistakes to Avoid
- ❌ Forgetting `self` as the first parameter in methods
- ❌ Using `self` in method calls: `my_dog.bark(self)` ❌ (should be `my_dog.bark()`)
- ❌ Not calling parent `__init__` in child classes
- ❌ Confusing class attributes with instance attributes

## See Also
- `example.py` - Working code examples
- `exercises.py` - Practice problems
- `solutions.py` - Solutions to exercises
