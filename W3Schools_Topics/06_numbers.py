# ============================================================
# Topic 06: Python Numbers
# ============================================================
# There are three numeric types in Python:
#   int     - whole numbers, positive or negative
#   float   - numbers with a decimal point
#   complex - numbers with a real and imaginary part

x = 10          # int
y = 10.5        # float
z = 3 + 4j      # complex

print(x, type(x))
print(y, type(y))
print(z, type(z))

# Basic arithmetic
a = 15
b = 4
print("Add:      ", a + b)
print("Subtract: ", a - b)
print("Multiply: ", a * b)
print("Divide:   ", a / b)   # always float result
print("Floor div:", a // b)  # whole number result
print("Remainder:", a % b)
print("Power:    ", a ** 2)

# Random number (Python has a built-in random module)
import random
print("Random number between 1 and 10:", random.randint(1, 10))

# ------------------------------------------------------------
# Practice:
# Q1: Print the remainder when 29 is divided by 6.
# Q2: Print 5 to the power of 3.
# ------------------------------------------------------------

# Answer to Q1
print("Remainder:", 29 % 6)

# Answer to Q2
print("Power:", 5 ** 3)
