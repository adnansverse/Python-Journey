# ============================================================
# Topic 23: Polymorphism
# ============================================================
# The word "polymorphism" means "many forms", and in
# programming it refers to methods, functions and operators
# with the same name that can be executed on many objects
# or classes.
#
# For example, the len() function can be used on different
# objects: a string, a tuple, a dictionary, and so on.
# That is polymorphism in action.

# Function polymorphism
# len() works on many types.
print(len("Hello World"))   # 11

my_tuple = ("apple", "banana", "cherry")
print(len(my_tuple))        # 3

my_dict = {"brand": "Ford", "model": "Mustang", "year": 1964}
print(len(my_dict))         # 3

# Class polymorphism
# Polymorphism is often used in class methods, where we can
# have multiple classes with the same method name.
#
# For example, say we have three classes: Car, Boat, and
# Plane, and they all have a method called move().
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Drive!")


class Boat:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Sail!")


class Plane:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Fly!")


car1 = Car("Ford", "Mustang")
boat1 = Boat("Ibiza", "Touring 20")
plane1 = Plane("Boeing", "747")

# Because of polymorphism we can execute the same method
# for all three classes.
for vehicle in (car1, boat1, plane1):
    vehicle.move()

# Inheritance class polymorphism
# If we use the example above and make a parent class called
# Vehicle, and make Car, Boat, Plane child classes of
# Vehicle, the child classes inherit the Vehicle methods,
# but can override them.
#
# In the example below the parent class Vehicle has a method
# called move(), and the child classes override it with
# their own version.
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def move(self):
        print("Move!")


class Car2(Vehicle):
    pass


class Boat2(Vehicle):
    def move(self):
        print("Sail!")


class Plane2(Vehicle):
    def move(self):
        print("Fly!")


car2 = Car2("Ford", "Mustang")
boat2 = Boat2("Ibiza", "Touring 20")
plane2 = Plane2("Boeing", "747")

for vehicle in (car2, boat2, plane2):
    print(vehicle.brand, vehicle.model)
    vehicle.move()

# Child classes inherit the properties and methods from the
# parent class. In the example above you can see that the
# Car2 class is empty, but it inherits brand, model, and
# move() from Vehicle.
#
# The Boat2 and Plane2 classes also inherit brand and model,
# but they override the move() method.

# ============================================================
# Practice
# ============================================================
# Q1. Create three classes: Dog, Cat and Bird. Each class
#     should have a sound() method that prints its own sound.
#     Then loop through objects of all three classes and
#     call sound() on each one.
#
# Solution:
class Dog:
    def sound(self):
        print("Woof!")


class Cat:
    def sound(self):
        print("Meow!")


class Bird:
    def sound(self):
        print("Tweet!")


for animal in (Dog(), Cat(), Bird()):
    animal.sound()

# Q2. Create a parent class Shape with an area() method that
#     prints "Area not defined". Create a child class Square
#     that overrides area() to return side * side, where side
#     is given in __init__. Print the area of a square with
#     side 5.
#
# Solution:
class Shape:
    def area(self):
        print("Area not defined")


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


square = Square(5)
print(square.area())   # 25
