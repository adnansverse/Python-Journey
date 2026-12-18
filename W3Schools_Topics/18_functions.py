# ============================================================
# Topic 18: Python Functions
# ============================================================
# A function is a block of code which only runs when it is
# called. You can pass data, known as parameters, into a
# function. A function can return data as a result.

# Creating a function: in Python a function is defined
# using the def keyword
def my_function():
    print("Hello from a function")

# Calling a function: to call a function, use the function
# name followed by parenthesis
my_function()

# Arguments: information can be passed into functions as
# arguments. Arguments are specified after the function
# name, inside the parentheses. You can add as many
# arguments as you want, just separate them with a comma.
# The following example has a function with one argument
# (fname). When the function is called, we pass along a
# first name, which is used inside the function to print
# the full name
def my_function(fname):
    print(fname + " Refsnes")

my_function("Emil")
my_function("Tobias")
my_function("Linus")

# Parameters or arguments? The terms parameter and argument
# can be used for the same thing: information that are
# passed into a function. From a function's perspective:
# a parameter is the variable listed inside the parentheses
# in the function definition, and an argument is the value
# that is sent to the function when it is called.

# Number of arguments: by default, a function must be
# called with the correct number of arguments. Meaning
# that if your function expects 2 arguments, you have to
# call the function with 2 arguments, not more, and not less
def my_function(fname, lname):
    print(fname + " " + lname)

my_function("Emil", "Refsnes")

# Arbitrary arguments, *args: if you do not know how many
# arguments that will be passed into your function, add a *
# before the parameter name in the function definition.
# This way the function will receive a tuple of arguments,
# and can access the items accordingly
def my_function(*kids):
    print("The youngest child is " + kids[2])

my_function("Emil", "Tobias", "Linus")

# Keyword arguments: you can also send arguments with the
# key = value syntax. This way the order of the arguments
# does not matter
def my_function(child3, child2, child1):
    print("The youngest child is " + child3)

my_function(child1="Emil", child2="Tobias", child3="Linus")

# Arbitrary keyword arguments, **kwargs: if you do not know
# how many keyword arguments that will be passed into your
# function, add two asterisk: ** before the parameter name
# in the function definition. This way the function will
# receive a dictionary of arguments
def my_function(**kid):
    print("His last name is " + kid["lname"])

my_function(fname="Tobias", lname="Refsnes")

# Default parameter value: the following example shows how
# to use a default parameter value. If we call the function
# without argument, it uses the default value
def my_function(country="Norway"):
    print("I am from " + country)

my_function("Sweden")
my_function("India")
my_function()
my_function("Brazil")

# Passing a list as an argument: you can send any data
# types of argument to a function (string, number, list,
# dictionary etc.), and it will be treated as the same data
# type inside the function
def my_function(food):
    for x in food:
        print(x)

fruits = ["apple", "banana", "cherry"]
my_function(fruits)

# Return values: to let a function return a value, use the
# return statement
def my_function(x):
    return 5 * x

print(my_function(3))
print(my_function(5))
print(my_function(9))

# The pass statement: function definitions cannot be empty,
# but if you for some reason have a function definition
# with no content, put in the pass statement to avoid
# getting an error
def my_function():
    pass

# Positional-only arguments: you can specify that a
# function can have ONLY positional arguments, or ONLY
# keyword arguments. To specify that a function can have
# only positional arguments, add , / after the arguments
def my_function(x, /):
    print(x)

my_function(3)

# Keyword-only arguments: to specify that a function can
# have only keyword arguments, add *, before the arguments
def my_function(*, x):
    print(x)

my_function(x=3)

# Combine positional-only and keyword-only: you can combine
# the two argument types in the same function. Any argument
# before the / are positional-only, and any argument after
# the * are keyword-only
def my_function(a, b, /, *, c, d):
    print(a + b + c + d)

my_function(5, 6, c=7, d=8)

# Recursion: Python also accepts function recursion, which
# means a defined function can call itself. Recursion is a
# common mathematical and programming concept. It means
# that a function calls itself. This has the benefit of
# meaning that you can loop through data to reach a result
def tri_recursion(k):
    if k > 0:
        result = k + tri_recursion(k - 1)
        print(result)
    else:
        result = 0
    return result

print("\n\nRecursion Example Results")
tri_recursion(6)

# ------------------------------------------------------------
# Practice:
# Q1: Write a function that takes a number and returns
#     its square, then print the square of 7.
# Q2: Write a function that takes a name and a default
#     greeting, then call it with and without a greeting.
# ------------------------------------------------------------

# Answer to Q1
def square(number):
    return number * number

print(square(7))

# Answer to Q2
def greet(name, greeting="Hello"):
    print(greeting + ", " + name + "!")

greet("Adnan")
greet("Adnan", "Welcome")
