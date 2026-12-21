# ============================================================
# Topic 21: Inheritance
# ============================================================
# Inheritance lets a class reuse the properties and methods
# of another class. This helps us write less repeated code.
#
# The parent class (also called the base class) is the class
# being inherited from.
# The child class (also called the derived class) is the
# class that inherits from the parent.
#
# Example: "Person" can be a parent class, and "Student"
# can be a child class. A student is a person, so Student
# can reuse Person's name property and introduce() method,
# and then add its own extra things.

# Create a parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"I am {self.name}, {self.age} years old."


# Create a child class
# Put the parent class name in brackets after the child name.
# If the child has no __init__() of its own, it simply uses
# the parent's __init__() and methods as they are.
class Teacher(Person):
    pass


teacher1 = Teacher("Karim Sir", 45)
print(teacher1.introduce())   # I am Karim Sir, 45 years old.

# Add the __init__() function to the child class
# When we add __init__() in the child, it overrides the
# parent's __init__(). So inside it, we must call the
# parent's __init__() ourselves to keep the parent's
# properties. The super() function does this: super()
# refers to the parent class.
class Student(Person):
    def __init__(self, name, age, roll):
        super().__init__(name, age)   # keep name and age
        self.roll = roll              # add a new property

    # Add a new method that only students have
    def study(self):
        return f"{self.name} (roll {self.roll}) is studying."


student1 = Student("Rahim", 20, 1)
print(student1.introduce())   # I am Rahim, 20 years old.
print(student1.study())       # Rahim (roll 1) is studying.

# A child class can also change (override) a parent method
# by defining a method with the same name. Python will use
# the child's version for child objects.
class GraduateStudent(Student):
    def __init__(self, name, age, roll, research_topic):
        super().__init__(name, age, roll)
        self.research_topic = research_topic

    def study(self):
        return f"{self.name} is researching {self.research_topic}."


grad1 = GraduateStudent("Nusrat", 24, 4, "machine learning")
print(grad1.introduce())   # I am Nusrat, 24 years old.
print(grad1.study())       # Nusrat is researching machine learning.

# ------------------------------------------------------------
# Practice:
# Q1: Make a parent class "Animal" with a name property and
#     a method speak() that returns "Some sound".
#     Make a child class "Dog" that overrides speak() to
#     return "Woof!". Create a dog and print its name and
#     its sound.
# Q2: Make a child class "Employee" from Person with an
#     extra property "job". Create an employee, print the
#     introduction from Person, and print the job.
# ------------------------------------------------------------

# Answer to Q1
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some sound"


class Dog(Animal):
    def speak(self):
        return "Woof!"


dog1 = Dog("Tommy")
print(dog1.name, "says", dog1.speak())   # Tommy says Woof!

# Answer to Q2
class Employee(Person):
    def __init__(self, name, age, job):
        super().__init__(name, age)
        self.job = job


employee1 = Employee("Sakib", 28, "software developer")
print(employee1.introduce())   # I am Sakib, 28 years old.
print("Job:", employee1.job)   # Job: software developer
