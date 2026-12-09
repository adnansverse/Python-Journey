# ============================================================
# Topic 12: Python Tuples
# ============================================================
# A tuple is a collection of items in one variable.
# Tuples are:
# - Ordered: the items keep the order you put them in.
# - Unchangeable: you cannot change, add or remove items
#   after the tuple is made (unlike a list).
# - Allow duplicates: the same value can appear many times.
# A tuple is written with round brackets ( ), and the items
# are separated by commas.
# Tuples are used when you have data that should not change,
# for example days of the week or the coordinates of a place.

# Create a tuple
fruits = ("apple", "banana", "cherry")
print(fruits)   # ('apple', 'banana', 'cherry')

numbers = (1, 5, 10, 15, 20)
print(numbers)  # (1, 5, 10, 15, 20)

mixed = ("Adnan", 21, True, 3.5)
print(mixed)    # ('Adnan', 21, True, 3.5)

# A tuple can also be made without brackets
colours = "red", "green", "blue"
print(colours)  # ('red', 'green', 'blue')

# Tuple length: how many items are in the tuple
print(len(fruits))   # 3

# A tuple with one item needs a comma after it,
# otherwise Python thinks it is just a normal value
one = ("apple",)
print(one)       # ('apple',)
print(type(one)) # <class 'tuple'>

not_a_tuple = ("apple")
print(not_a_tuple)       # apple
print(type(not_a_tuple)) # <class 'str'>

# Access items by index (counting starts at 0)
print(fruits[0])    # apple  (the first item)
print(fruits[1])    # banana (the second item)
print(fruits[2])    # cherry (the third item)

# Negative indexing: -1 is the last item, -2 the second last
print(fruits[-1])   # cherry
print(fruits[-2])   # banana

# Range of indexes: a slice gives a new tuple from part of it
print(fruits[0:2])  # ('apple', 'banana')  (index 0 and 1)
print(fruits[:2])   # ('apple', 'banana')  (from the start)
print(fruits[1:])   # ('banana', 'cherry') (to the end)

# Check if an item is in the tuple
print("banana" in fruits)       # True
print("mango" in fruits)        # False
print("mango" not in fruits)    # True

# Tuples are unchangeable, so this would give an error:
# fruits[1] = "mango"   # TypeError: 'tuple' object does not support item assignment

# To change a tuple, turn it into a list, change the list,
# then turn it back into a tuple
fruit_list = list(fruits)
fruit_list[1] = "mango"
fruits = tuple(fruit_list)
print(fruits)   # ('apple', 'mango', 'cherry')

# Add items the same way: change to a list, then append
fruit_list = list(fruits)
fruit_list.append("grape")
fruits = tuple(fruit_list)
print(fruits)   # ('apple', 'mango', 'cherry', 'grape')

# You can also add tuples together with +
more_fruits = ("melon", "papaya")
fruits = fruits + more_fruits
print(fruits)   # ('apple', 'mango', 'cherry', 'grape', 'melon', 'papaya')

# Remove an item the same way: change to a list, then remove
fruit_list = list(fruits)
fruit_list.remove("mango")
fruits = tuple(fruit_list)
print(fruits)   # ('apple', 'cherry', 'grape', 'melon', 'papaya')

# Unpacking: put the items of a tuple into separate variables
fruits = ("apple", "banana", "cherry")
green, yellow, red = fruits
print(green)    # apple
print(yellow)   # banana
print(red)      # cherry

# Use * to collect the rest of the items into a list
fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
green, yellow, *rest = fruits
print(green)    # apple
print(yellow)   # banana
print(rest)     # ['cherry', 'strawberry', 'raspberry']

# Loop through a tuple
fruits = ("apple", "banana", "cherry")
for fruit in fruits:
    print(fruit)

# Loop with the index number too
for i in range(len(fruits)):
    print(i, fruits[i])

# Join two tuples with +
a = (1, 2, 3)
b = (4, 5, 6)
c = a + b
print(c)   # (1, 2, 3, 4, 5, 6)

# Multiply a tuple with * to repeat it
d = a * 2
print(d)   # (1, 2, 3, 1, 2, 3)

# Tuple methods: count() and index()
nums = (3, 1, 4, 1, 5)
print(nums.count(1))   # 2 (how many times 1 appears)
print(nums.index(4))   # 2 (the index of the first 4)

# ------------------------------------------------------------
# Practice:
# Q1: Make a tuple of your 5 favourite foods. Print the first
#     item, the last item, and how many foods are in the tuple.
#     Then unpack the tuple into 5 separate variables and print
#     the third one.
# Q2: Make two tuples: one with the numbers 1, 2, 3 and one
#     with 4, 5, 6. Join them into one tuple, then use a loop to
#     print each number and its double.
# ------------------------------------------------------------

# Answer to Q1
foods = ("biryani", "pizza", "fuchka", "mango", "ice cream")
print(foods[0])    # biryani
print(foods[-1])   # ice cream
print(len(foods))  # 5
first, second, third, fourth, fifth = foods
print(third)       # fuchka

# Answer to Q2
first_part = (1, 2, 3)
second_part = (4, 5, 6)
all_numbers = first_part + second_part
print(all_numbers)   # (1, 2, 3, 4, 5, 6)
for number in all_numbers:
    print(number, number * 2)
