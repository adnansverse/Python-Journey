# ============================================================
# Topic 16: Python While Loops
# ============================================================
# Python has two primitive loop commands:
# - while loops
# - for loops
# With the while loop we can execute a set of statements as
# long as a condition is true.

# Print i as long as i is less than 6
i = 1
while i < 6:
    print(i)
    i += 1

# Note: remember to increment i, or else the loop will
# continue forever. The while loop requires relevant
# variables to be ready; in this example we need to define
# an indexing variable, i, which we set to 1 before the loop.

# The break statement: with the break statement we can stop
# the loop even if the while condition is true
i = 1
while i < 6:
    print(i)
    if i == 3:
        break
    i += 1

# The continue statement: with the continue statement we can
# stop the current iteration, and continue with the next
i = 0
while i < 6:
    i += 1
    if i == 3:
        continue
    print(i)

# The else statement: with the else statement we can run a
# block of code once when the condition no longer is true
i = 1
while i < 6:
    print(i)
    i += 1
else:
    print("i is no longer less than 6")

# ------------------------------------------------------------
# Practice:
# Q1: Use a while loop to print the even numbers from 2 to 10.
# Q2: Use a while loop to find the sum of the numbers from
#     1 to 10, then print the total.
# ------------------------------------------------------------

# Answer to Q1
number = 2
while number <= 10:
    print(number)
    number += 2

# Answer to Q2
total = 0
number = 1
while number <= 10:
    total += number
    number += 1
print("Total:", total)
