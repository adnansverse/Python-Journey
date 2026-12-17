# ============================================================
# Topic 17: Python For Loops
# ============================================================
# A for loop is used for iterating over a sequence (that is
# either a list, a tuple, a dictionary, a set, or a string).
# This is less like the for keyword in other programming
# languages, and works more like an iterator method as found
# in other object-oriented programming languages.
# With the for loop we can execute a set of statements, once
# for each item in a list, tuple, set etc.

# Print each fruit in a fruit list
fruits = ["apple", "banana", "cherry"]
for x in fruits:
    print(x)

# Looping through a string: even strings are iterable
# objects, they contain a sequence of characters
for x in "banana":
    print(x)

# The break statement: with the break statement we can stop
# the loop before it has looped through all the items
fruits = ["apple", "banana", "cherry"]
for x in fruits:
    print(x)
    if x == "banana":
        break

# The continue statement: with the continue statement we can
# stop the current iteration of the loop, and continue with
# the next
fruits = ["apple", "banana", "cherry"]
for x in fruits:
    if x == "banana":
        continue
    print(x)

# The range() function: to loop through a set of code a
# specified number of times, we can use the range() function.
# range() returns a sequence of numbers, starting from 0 by
# default, and increments by 1 (by default), and ends at a
# specified number
for x in range(6):
    print(x)

# range() with a start value: range(2, 6) means values from
# 2 to 6 (but not including 6)
for x in range(2, 6):
    print(x)

# range() with an increment value: the third parameter is
# the step - here the sequence increases by 3 each time
for x in range(2, 30, 3):
    print(x)

# Else in for loop: the else keyword in a for loop specifies
# a block of code to be executed when the loop is finished.
# Note: the else block will NOT be executed if the loop is
# stopped by a break statement
for x in range(6):
    print(x)
else:
    print("Finally finished!")

# Nested loops: a nested loop is a loop inside a loop. The
# "inner loop" will be executed one time for each iteration
# of the "outer loop"
adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]
for x in adj:
    for y in fruits:
        print(x, y)

# The pass statement: for loops cannot be empty, but if you
# for some reason have a for loop with no content, put in the
# pass statement to avoid getting an error
for x in [0, 1, 2]:
    pass

# ------------------------------------------------------------
# Practice:
# Q1: Use a for loop with range() to print the numbers
#     from 1 to 10.
# Q2: Use a for loop to print the square of each number
#     in the list [1, 2, 3, 4, 5].
# ------------------------------------------------------------

# Answer to Q1
for number in range(1, 11):
    print(number)

# Answer to Q2
numbers = [1, 2, 3, 4, 5]
for number in numbers:
    print(number * number)
