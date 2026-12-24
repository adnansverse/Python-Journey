# ============================================================
# Topic 24: Scope
# ============================================================
# A variable is only available from inside the region it is
# created. This is called scope.
#
# There are two main kinds of scope in Python:
# - Local scope: a variable created inside a function. It can
#   only be used inside that function.
# - Global scope: a variable created in the main body of the
#   code. It can be used everywhere, inside and outside
#   functions.

# Local scope
# The variable x is created inside the function, so it
# belongs to the local scope of that function. It can only
# be used inside the function.
def my_function():
    x = 300
    print(x)


my_function()

# Function inside a function
# As explained above, a variable x is not available outside
# the function, but it is available for any function inside
# the function.
def outer_function():
    x = 300

    def inner_function():
        print(x)

    inner_function()


outer_function()

# Global scope
# A variable created in the main body of the Python code is
# a global variable and belongs to the global scope. Global
# variables are available from within any scope, global and
# local.
y = 300


def print_global():
    print(y)


print_global()
print(y)

# Naming variables
# If you operate with the same variable name inside and
# outside of a function, Python will treat them as two
# separate variables, one available in the global scope
# (outside the function) and one available in the local
# scope (inside the function).
z = 300


def local_z():
    z = 200
    print(z)


local_z()
print(z)

# Global keyword
# If you need to create a global variable, but are stuck in
# the local scope, you can use the global keyword. The
# global keyword makes the variable global.
def make_global():
    global a
    a = 300


make_global()
print(a)

# Also, use the global keyword if you want to make a change
# to a global variable inside a function.
b = 300


def change_global():
    global b
    b = 200


change_global()
print(b)

# Nonlocal keyword
# The nonlocal keyword is used to work with variables inside
# nested functions, where the variable should not belong to
# the inner function. Use the nonlocal keyword to declare
# that the variable is not local.
def outer_counter():
    c = "Jane"

    def inner_counter():
        nonlocal c
        c = "hello"

    inner_counter()
    return c


print(outer_counter())

# ============================================================
# Practice
# ============================================================

# Practice 1: Create a global variable called "city" with
# the value "Dhaka". Then write a function that prints the
# city, call the function, and also print the city outside
# the function.
city = "Dhaka"


def show_city():
    print(city)


show_city()
print(city)

# Practice 2: Create a global variable "score" with the
# value 10. Then write a function that uses the global
# keyword to change score to 20. Call the function and
# print score to check the change.
score = 10


def update_score():
    global score
    score = 20


update_score()
print(score)
