# ============================================================
# Topic 05: Python Data Types
# ============================================================
# Every value in Python has a data type.
# Use type() to check the type of a value.
#
# Common types:
#   str       - text               "Hello"
#   int       - whole number       20
#   float     - decimal number     20.5
#   bool      - True or False      True
#   list      - ordered collection [1, 2, 3]
#   tuple     - fixed collection   (1, 2, 3)
#   set       - unique values      {1, 2, 3}
#   dict      - key : value pairs  {"name": "Adnan"}

text = "Hello"
number = 20
price = 20.5
is_ready = True
fruits = ["apple", "banana", "mango"]
point = (10, 20)
unique_numbers = {1, 2, 3}
person = {"name": "Adnan", "age": 21}

print(type(text))
print(type(number))
print(type(price))
print(type(is_ready))
print(type(fruits))
print(type(point))
print(type(unique_numbers))
print(type(person))

# ------------------------------------------------------------
# Practice:
# Q1: Create one variable of type str, int and float,
#     then print the type of each.
# ------------------------------------------------------------

# Answer to Q1
a = "Python"
b = 100
c = 9.5
print(type(a))
print(type(b))
print(type(c))
