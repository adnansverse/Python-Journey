# ============================================================
# Topic 04: Python Variables
# ============================================================
# Variables store data. In Python you create a variable
# the moment you assign a value to it - no declaration needed.
#
# Rules:
# - A variable name must start with a letter or _
# - It cannot start with a number
# - Only letters, numbers and _ are allowed
# - Names are case-sensitive

name = "Adnan"      # str (text)
age = 21            # int (whole number)
height = 5.8        # float (decimal number)
is_student = True   # bool (True / False)

print(name)
print(age)
print(height)
print(is_student)

# Changing a value
age = 22
print("New age:", age)

# Many values to multiple variables
x, y, z = 1, 2, 3
print(x, y, z)

# One value to many variables
a = b = c = 10
print(a, b, c)

# ------------------------------------------------------------
# Practice:
# Q1: Create variables for your city and country and print them.
# Q2: Store 2 numbers in variables and print their sum.
# ------------------------------------------------------------

# Answer to Q1
city = "Dhaka"
country = "Bangladesh"
print(city, country)

# Answer to Q2
num1 = 15
num2 = 25
print("Sum:", num1 + num2)
