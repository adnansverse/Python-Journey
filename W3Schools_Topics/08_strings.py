# ============================================================
# Topic 08: Python Strings
# ============================================================
# A string is text written inside quotes.
# You can use single quotes '...' or double quotes "...".
# A string is a list of characters: each character has a position
# (index) starting from 0. You can also count from the end using
# negative indexes: -1 is the last character.

# Strings with single and double quotes
print('Hello')
print("Hello")
print("It's a nice day")   # double quotes let you use ' inside

# A string on many lines uses three quotes
message = """Python is fun,
and I am learning
one topic at a time."""
print(message)

# Indexing: get one character by its position
name = "Adnan"
print(name[0])    # A  (first character)
print(name[1])    # d
print(name[-1])   # n  (last character)

# Slicing: get a part of the string (start is included, end is not)
print(name[0:3])   # Adn
print(name[2:])    # nan  (from index 2 to the end)
print(name[:3])    # Adn  (from the start to index 3)

# Length of a string
print(len(name))   # 5

# Loop through the letters of a string
for letter in "Python":
    print(letter)

# Check if a word is inside a string
text = "I love learning Python"
print("Python" in text)       # True
print("Java" not in text)     # True

# Change a string (these make a NEW string, the old one stays the same)
word = "  hello world  "
print(word.upper())      # HELLO WORLD
print(word.lower())      # hello world
print(word.strip())      # hello world  (spaces removed from both ends)
print(word.replace("world", "Python"))  # hello Python
print("apple,banana,mango".split(","))  # ['apple', 'banana', 'mango']

# Join strings together
first = "Adnan"
last = "Salim"
print(first + " " + last)   # Adnan Salim

# Put values inside a string with f-strings
age = 21
print(f"My name is {first} and I am {age} years old.")

# Escape character: backslash lets you use a quote inside quotes
print("He said, \"Python is easy!\"")

# ------------------------------------------------------------
# Practice:
# Q1: Print the length of the string "Programming" and its
#     first and last characters.
# Q2: Change "i love python" to upper case, then replace
#     "PYTHON" with "CODING" and print the result.
# ------------------------------------------------------------

# Answer to Q1
word = "Programming"
print(len(word))
print(word[0])
print(word[-1])

# Answer to Q2
sentence = "i love python"
print(sentence.upper().replace("PYTHON", "CODING"))
