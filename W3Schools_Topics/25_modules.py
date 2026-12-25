# ============================================================
# Topic 25: Modules
# ============================================================
# A module is a file containing Python code: functions,
# variables and classes that we want to use in another file.
# Think of a module as a code library we can borrow from.
#
# Python already comes with many built-in modules, and we
# can also create our own modules.
#
# We use the import keyword to bring a module into our file.

# Importing a built-in module
# The math module has mathematical functions. After importing
# it, we use its functions with the syntax: module.function()
import math

print(math.sqrt(64))
print(math.pi)

# Importing with an alias
# We can give a module a shorter name using the as keyword.
# This is called an alias. Here platform is imported as pf.
# The platform module gives information about our computer.
import platform as pf

print(pf.system())

# Importing only one part of a module
# We can import only the part we need using the from keyword.
# Then we can use that part directly, without the module name.
from math import sqrt

print(sqrt(81))

# Variables in a module
# A module can also contain variables, not only functions.
# For example, our own module file called mymodule.py could
# contain:
#
#   person = {
#       "name": "Adnan",
#       "age": 20,
#       "country": "Bangladesh"
#   }
#
# Then in another file in the same folder we would write:
#
#   import mymodule
#   print(mymodule.person["name"])
#
# A function in our own module works the same way:
#
#   # inside mymodule.py
#   def greeting(name):
#       print("Hello, " + name)
#
#   # in the main file
#   import mymodule
#   mymodule.greeting("Adnan")

# The dir() function
# The built-in dir() function lists all the function names
# (and variable names) inside a module. It is very useful
# for exploring a new module.
print(dir(math)[:5])

# ============================================================
# Practice
# ============================================================

# Practice 1: Import the math module and print the square
# root of 144, and the value of pi rounded to 2 decimal
# places using round().
print(math.sqrt(144))
print(round(math.pi, 2))

# Practice 2: Import only the ceil function from the math
# module using the from keyword, then print ceil(4.2).
# ceil rounds a number up to the nearest whole number.
from math import ceil

print(ceil(4.2))
