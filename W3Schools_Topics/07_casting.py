# ============================================================
# Topic 07: Python Casting
# ============================================================
# Casting means changing the type of a value.
#   int()   - converts to a whole number
#   float() - converts to a decimal number
#   str()   - converts to text

# int() examples
print(int(10.9))     # 10  (decimal part is cut off)
print(int("25"))     # 25  (text number becomes a real number)

# float() examples
print(float(10))     # 10.0
print(float("3.5"))  # 3.5

# str() examples
print(str(100))      # "100" as text
print("I am " + str(21) + " years old")  # text + number needs str()

# Without casting, text + number gives an error:
# print("Age: " + 21)   <- TypeError, do not do this

# ------------------------------------------------------------
# Practice:
# Q1: Convert the text "50" into a number and add 10 to it.
# Q2: Convert 7.8 into an int and print it.
# ------------------------------------------------------------

# Answer to Q1
num = int("50")
print(num + 10)

# Answer to Q2
print(int(7.8))
