# ============================================================
# Topic 15: Python If ... Else
# ============================================================
# Python supports conditions from mathematics:
# - Equals: a == b
# - Not equals: a != b
# - Less than: a < b
# - Less than or equal to: a <= b
# - Greater than: a > b
# - Greater than or equal to: a >= b
# These conditions can be used in "if statements" and loops.
# An if statement is written with the if keyword. Python uses
# indentation (spaces at the beginning of a line) to define
# the scope of the code. Other languages often use curly
# brackets for this purpose.

# Basic if statement
a = 33
b = 200
if b > a:
    print("b is greater than a")

# Indentation is very important. Without indentation, Python
# will give an error. The block below is indented correctly.
x = 10
if x > 5:
    print("x is greater than 5")
    print("This line is also inside the if block")
print("This line is outside the if block")

# elif: Python's way of saying "if the previous conditions
# were not true, then try this condition"
a = 33
b = 33
if b > a:
    print("b is greater than a")
elif a == b:
    print("a and b are equal")

# else catches anything which is not caught by the
# preceding conditions
a = 200
b = 33
if b > a:
    print("b is greater than a")
elif a == b:
    print("a and b are equal")
else:
    print("a is greater than b")

# You can also have an else without an elif
a = 200
b = 33
if b > a:
    print("b is greater than a")
else:
    print("b is not greater than a")

# Short hand if: if you have only one statement to execute,
# you can put it on the same line as the if statement
if a > b: print("a is greater than b")

# Short hand if ... else: one statement for if, and one for else
a = 2
b = 330
print("A") if a > b else print("B")

# This technique is known as a ternary operator, or
# conditional expression. You can also have multiple else
# statements on the same line
a = 330
b = 330
print("A") if a > b else print("=") if a == b else print("B")

# and: a logical operator used to combine conditional
# statements. It returns True if both statements are true
a = 200
b = 33
c = 500
if a > b and c > a:
    print("Both conditions are True")

# or: returns True if one of the statements is true
if a > b or a > c:
    print("At least one of the conditions is True")

# not: reverses the result, returns False if the result is True
if not a > b:
    print("a is NOT greater than b")
else:
    print("a is greater than b")

# Nested if: you can have if statements inside if statements
x = 41
if x > 10:
    print("Above ten,")
    if x > 20:
        print("and also above 20!")
    else:
        print("but not above 20.")

# The pass statement: if statements cannot be empty, but if
# you for some reason have an if statement with no content,
# put in the pass statement to avoid getting an error
a = 33
b = 200
if b > a:
    pass

# ------------------------------------------------------------
# Practice:
# Q1: Given marks = 75, print "Pass" if marks is 40 or more,
#     otherwise print "Fail". Then use elif to print a grade:
#     "A" for 80+, "B" for 60+, "C" for 40+, else "Fail".
# Q2: Given age = 20 and has_id = True, print "You can enter"
#     if age is 18 or more and has_id is True, otherwise
#     print "You cannot enter".
# ------------------------------------------------------------

# Answer to Q1
marks = 75
if marks >= 40:
    print("Pass")
else:
    print("Fail")

if marks >= 80:
    print("A")
elif marks >= 60:
    print("B")
elif marks >= 40:
    print("C")
else:
    print("Fail")

# Answer to Q2
age = 20
has_id = True
if age >= 18 and has_id:
    print("You can enter")
else:
    print("You cannot enter")
