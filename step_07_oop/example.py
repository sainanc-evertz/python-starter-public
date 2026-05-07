# Example: Object-Oriented Programming

print("=== BASIC CLASS ===\n")

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def bark(self):
        print(f"{self.name} says: Woof!")
    
    def info(self):
        print(f"{self.name} is {self.age} years old")

dog1 = Dog("Buddy", 3)
dog1.bark()
dog1.info()

print("\n=== CLASS WITH METHODS ===\n")

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited ${amount}. New balance: ${self.balance}")
    
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew ${amount}. New balance: ${self.balance}")
        else:
            print("Insufficient funds!")

account = BankAccount("Alice", 1000)
account.deposit(500)
account.withdraw(200)

print("\n=== INHERITANCE ===\n")

class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        print(f"{self.name} makes a sound")

class Cat(Animal):
    def speak(self):
        print(f"{self.name} says: Meow!")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} says: Woof!")

animals = [Cat("Whiskers"), Dog("Rex"), Animal("Generic")]
for animal in animals:
    animal.speak()

print("\n=== SPECIAL METHODS ===\n")

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def __str__(self):
        return f"Person: {self.name}, age {self.age}"
    
    def __eq__(self, other):
        return self.age == other.age

p1 = Person("Alice", 25)
p2 = Person("Bob", 25)

print(p1)
print(p1 == p2)
