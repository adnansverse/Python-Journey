# ============================================================
# Topic 20: Classes & Objects
# ============================================================
# Python is an object-oriented programming language.
# Almost everything in Python is an object, with its
# properties and methods.
#
# A class is like an object constructor, or a "blueprint"
# for creating objects. An object is one real thing made
# from that blueprint.
#
# Example: "Student" is a class (blueprint). Rahim and
# Nusrat are objects (real students) made from it.

# Create a class
class Student:
    # __init__() is a special function that runs automatically
    # when a new object is created. Use it to give values to
    # the object's properties.
    # "self" is a reference to the current object itself.
    # It is used to access the variables that belong to
    # the class. It does not have to be named "self", but
    # it must be the first parameter of any function in
    # the class.
    def __init__(self, name, roll, marks):
        self.name = name      # object property
        self.roll = roll
        self.marks = marks

    # A method is a function that belongs to the object.
    def grade(self):
        if self.marks >= 80:
            return "A"
        elif self.marks >= 60:
            return "B"
        elif self.marks >= 40:
            return "C"
        else:
            return "F"

    def introduce(self):
        return f"I am {self.name}, roll {self.roll}, grade {self.grade()}."


# Create objects from the class
rahim = Student("Rahim", 1, 85)
nusrat = Student("Nusrat", 4, 55)

# Access object properties with dot notation
print(rahim.name)          # Rahim
print(rahim.marks)         # 85

# Call object methods
print(rahim.introduce())   # I am Rahim, roll 1, grade A.
print(nusrat.introduce())  # I am Nusrat, roll 4, grade C.

# Modify an object property
nusrat.marks = 92
print(nusrat.introduce())  # I am Nusrat, roll 4, grade A.

# The __str__() function controls what is returned when
# the object is printed. Without it, Python prints the
# object's memory address instead of something readable.
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"


book1 = Book("Python Basics", "Adnan")
print(book1)               # Python Basics by Adnan

# You can delete a property with the del keyword, and
# delete a whole object the same way:
#   del book1.author
#   del book1
#
# Class definitions cannot be empty, but if you ever need
# an empty class for some reason, put in the pass statement:
#   class Empty:
#       pass

# ------------------------------------------------------------
# Practice:
# Q1: Make a class "Car" with brand and year properties,
#     and a method describe() that returns "Brand (Year)".
#     Create a Toyota from 2024 and print its description.
# Q2: Create two Student objects and print the name of
#     the one who got more marks.
# ------------------------------------------------------------

# Answer to Q1
class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def describe(self):
        return f"{self.brand} ({self.year})"


car1 = Car("Toyota", 2024)
print(car1.describe())     # Toyota (2024)

# Answer to Q2
sakib = Student("Sakib", 3, 95)
tanvir = Student("Tanvir", 5, 80)
winner = sakib if sakib.marks > tanvir.marks else tanvir
print("Higher marks:", winner.name)   # Higher marks: Sakib
