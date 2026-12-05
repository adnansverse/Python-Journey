# ============================================================
# Topic 10: Python Operators
# ============================================================
# Operators are special symbols that do a job on values.
# For example, + adds two numbers, and == checks if two
# values are equal.
# Python has these groups of operators:
# - Arithmetic operators: + - * / % ** //
# - Assignment operators: = += -= *= /= %= //= **= &= |= ^= >>= <<=
# - Comparison operators: == != > < >= <=
# - Logical operators: and or not
# - Identity operators: is, is not
# - Membership operators: in, not in
# - Bitwise operators: & | ^ ~ << >>

# Arithmetic operators (work on numbers)
x = 10
y = 3
print(x + y)    # 13  (addition)
print(x - y)    # 7   (subtraction)
print(x * y)    # 30  (multiplication)
print(x / y)    # 3.3333333333333335  (division, always a float)
print(x % y)    # 1   (modulus: the remainder of 10 / 3)
print(x ** y)   # 1000 (exponent: 10 to the power of 3)
print(x // y)   # 3   (floor division: 10 / 3, rounded down)

# Assignment operators (give a value to a variable)
a = 5
a += 3    # same as: a = a + 3
print(a)  # 8
a -= 2    # same as: a = a - 2
print(a)  # 6
a *= 4    # same as: a = a * 4
print(a)  # 24
a /= 6    # same as: a = a / 6
print(a)  # 4.0
a %= 3    # same as: a = a % 3
print(a)  # 1.0

# Comparison operators (compare two values, answer True or False)
print(5 == 5)   # True  (equal to)
print(5 != 5)   # False (not equal to)
print(5 > 3)    # True  (greater than)
print(5 < 3)    # False (less than)
print(5 >= 5)   # True  (greater than or equal to)
print(5 <= 4)   # False (less than or equal to)

# Logical operators (combine True/False values)
print(True and False)   # False (and: both must be True)
print(True or False)    # True  (or: at least one must be True)
print(not True)         # False (not: flips True to False)

age = 20
has_ticket = True
if age >= 18 and has_ticket:
    print("You can enter.")
else:
    print("You cannot enter.")

# Identity operators (check if two variables are the same object)
b = [1, 2, 3]
c = b
d = [1, 2, 3]
print(b is c)       # True  (c is the same list object as b)
print(b is d)       # False (d looks the same, but is a different object)
print(b is not d)   # True

# Membership operators (check if a value is inside a sequence)
fruits = ["apple", "banana", "cherry"]
print("banana" in fruits)       # True
print("mango" in fruits)        # False
print("mango" not in fruits)    # True
print("a" in "banana")          # True  (the letter "a" is in "banana")

# Bitwise operators (work on the bits of numbers)
# 5 is 101 in binary, 3 is 011 in binary
print(5 & 3)    # 1  (AND: 101 & 011 = 001)
print(5 | 3)    # 7  (OR: 101 | 011 = 111)
print(5 ^ 3)    # 6  (XOR: 101 ^ 011 = 110)
print(~5)       # -6 (NOT: flips every bit)
print(5 << 1)   # 10 (shift left: 101 becomes 1010)
print(5 >> 1)   # 2  (shift right: 101 becomes 10)

# Operator precedence (which operator runs first)
# ** runs before * and /, which run before + and -
print(2 + 3 * 4)        # 14 (3 * 4 first, then + 2)
print((2 + 3) * 4)      # 20 (brackets run first)
print(2 ** 3 * 2)       # 16 (2 ** 3 = 8, then 8 * 2)

# ------------------------------------------------------------
# Practice:
# Q1: A shop sells pencils for 7 taka each. Use arithmetic
#     operators to find the total price of 12 pencils, and
#     how many taka are left if you pay with 100 taka.
# Q2: Use comparison and logical operators: check if a number
#     is between 10 and 20 (greater than 10 AND less than 20),
#     and print the result for the numbers 15 and 25.
# ------------------------------------------------------------

# Answer to Q1
price_each = 7
count = 12
total = price_each * count
print(total)          # 84
print(100 - total)    # 16

# Answer to Q2
number = 15
print(number > 10 and number < 20)   # True
number = 25
print(number > 10 and number < 20)   # False
