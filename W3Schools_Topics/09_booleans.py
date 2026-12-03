# ============================================================
# Topic 09: Python Booleans
# ============================================================
# A Boolean is a value that is either True or False.
# Booleans are the answer to a yes/no question, like:
# "Is 5 bigger than 3?" -> True
# Booleans are used to make decisions in a program:
# if something is True, do this; if it is False, do that.
# In Python, True and False start with a capital letter.

# A Boolean value
is_student = True
has_passed = False
print(is_student)   # True
print(has_passed)   # False

# Comparisons give a Boolean answer
print(10 > 9)    # True
print(10 == 9)   # False
print(10 < 9)    # False
print(5 != 3)    # True  (!= means "not equal")
print(7 >= 7)    # True  (>= means "greater than or equal to")
print(4 <= 3)    # False (<= means "less than or equal to")

# The bool() function tells you if a value is True or False
print(bool("Hello"))   # True  (a non-empty string is True)
print(bool(15))        # True  (any number except 0 is True)
print(bool(""))        # False (an empty string is False)
print(bool(0))         # False (0 is False)
print(bool(None))      # False (None is False)

# Most values are True. These are the common False values:
# False, 0, "", [], {}, (), None
print(bool([]))    # False (an empty list is False)
print(bool([1]))   # True  (a list with something in it is True)

# Booleans in an if statement
age = 18
if age >= 18:
    print("You are an adult.")
else:
    print("You are not an adult yet.")

# Combine Booleans with and, or, not
print(True and False)   # False (and needs BOTH to be True)
print(True or False)    # True  (or needs only ONE to be True)
print(not True)         # False (not flips the value)

is_sunny = True
is_warm = False
if is_sunny and is_warm:
    print("A perfect day!")
else:
    print("Not a perfect day.")

# ------------------------------------------------------------
# Practice:
# Q1: Check if 8 is greater than 5, and print the Boolean
#     result. Then use bool() to check if the number 0 and
#     the string "Python" are True or False.
# Q2: Write an if statement: if it is raining OR cold,
#     print "Stay inside". Otherwise print "Go outside".
# ------------------------------------------------------------

# Answer to Q1
print(8 > 5)          # True
print(bool(0))        # False
print(bool("Python")) # True

# Answer to Q2
is_raining = True
is_cold = False
if is_raining or is_cold:
    print("Stay inside")
else:
    print("Go outside")
