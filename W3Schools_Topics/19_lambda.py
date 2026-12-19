# ============================================================
# Topic 19: Python Lambda
# ============================================================
# A lambda is a small anonymous function. Anonymous means
# it does not need a name like a normal def function.
# A lambda can take any number of arguments, but it can
# only have one expression. That expression is calculated
# and returned automatically - no return keyword is needed.
#
# Syntax:
#   lambda arguments : expression

# A simple lambda: add 10 to a number
x = lambda a : a + 10
print(x(5))

# A lambda can take more than one argument
x = lambda a, b : a * b
print(x(5, 6))

x = lambda a, b, c : a + b + c
print(x(5, 6, 2))

# Why use lambda? The real power is when you use a lambda
# as an anonymous function inside another function.
# Say you have a function that takes one argument, and
# that argument is multiplied by an unknown number
def myfunc(n):
    return lambda a : a * n

# Use that function to make a doubler
mydoubler = myfunc(2)
print(mydoubler(11))

# Use the same function to make a tripler
mytripler = myfunc(3)
print(mytripler(11))

# Both can be made from the same function definition
print(mydoubler(5))
print(mytripler(5))

# Lambda is also handy for short jobs, for example when
# sorting a list of tuples by the second value
students = [("Adnan", 85), ("Rahim", 92), ("Karim", 78)]
students.sort(key=lambda student: student[1])
print(students)

# ------------------------------------------------------------
# Practice:
# Q1: Write a lambda that takes a number and returns
#     its square, then print the square of 9.
# Q2: Write a function that returns a lambda which adds
#     a fixed number, then make an "add 100" function
#     and print the result for 25.
# ------------------------------------------------------------

# Answer to Q1
square = lambda number : number * number
print(square(9))

# Answer to Q2
def make_adder(n):
    return lambda a : a + n

add_hundred = make_adder(100)
print(add_hundred(25))
