# ============================================================
# Topic 13: Python Sets
# ============================================================
# A set is a collection of items in one variable.
# Sets are:
# - Unordered: the items have no fixed order, so you cannot
#   be sure in which order they will appear.
# - Unchangeable: you cannot change an item inside a set,
#   but you can add new items and remove items.
# - No duplicates: every item in a set is unique. If you put
#   the same value twice, Python keeps it only once.
# A set is written with curly brackets { }, and the items
# are separated by commas.
# Sets are useful when you want only the unique values,
# for example the unique subjects a student is taking.

# Create a set
fruits = {"apple", "banana", "cherry"}
print(fruits)   # the items may appear in any order

# Duplicates are ignored
numbers = {1, 2, 2, 3, 3, 3}
print(numbers)  # {1, 2, 3}

# True and 1 are seen as the same value in a set,
# and False and 0 are also seen as the same value
values = {True, 1, False, 0, 2}
print(values)   # {False, True, 2} (only one of each pair stays)

# Set length: how many items are in the set
print(len(fruits))   # 3

# A set can hold different data types
mixed = {"Adnan", 21, True, 3.5}
print(mixed)
print(type(mixed))   # <class 'set'>

# You can also make a set with the set() constructor
colours = set(("red", "green", "blue"))
print(colours)

# An empty set must be made with set(), because {}
# on its own makes an empty dictionary, not a set
empty = set()
print(empty)         # set()
print(type(empty))   # <class 'set'>

# You cannot access set items by index, because sets
# are unordered. This would give an error:
# print(fruits[0])   # TypeError: 'set' object is not subscriptable

# Instead, loop through the set to see every item
for fruit in fruits:
    print(fruit)

# Check if an item is in the set
print("banana" in fruits)       # True
print("mango" in fruits)        # False
print("mango" not in fruits)    # True

# Add one item with add()
fruits.add("orange")
print(fruits)

# Add many items with update() - it can take a set,
# a list, a tuple or any other collection
more_fruits = {"mango", "papaya"}
fruits.update(more_fruits)
print(fruits)

tropical = ["pineapple", "coconut"]
fruits.update(tropical)
print(len(fruits))   # 8

# Remove an item with remove()
# If the item does not exist, remove() gives an error
fruits.remove("banana")
print("banana" in fruits)   # False

# discard() also removes an item, but it does NOT
# give an error if the item does not exist
fruits.discard("banana")   # no error, banana is already gone
fruits.discard("orange")
print("orange" in fruits)   # False

# pop() removes one item, but because sets are unordered
# you cannot be sure which item will be removed.
# It returns the removed item.
removed = fruits.pop()
print("Removed:", removed)
print(len(fruits))   # 5

# clear() empties the set
temp = {1, 2, 3}
temp.clear()
print(temp)   # set()

# del deletes the whole set
del temp
# print(temp)   # NameError: name 'temp' is not defined

# Join two sets with union(): all items from both sets
a = {1, 2, 3}
b = {3, 4, 5}
print(a.union(b))   # {1, 2, 3, 4, 5}
print(a | b)        # {1, 2, 3, 4, 5} (same as union)

# update() also joins, but it changes the first set itself
a.update(b)
print(a)   # {1, 2, 3, 4, 5}

# intersection(): only the items that are in BOTH sets
x = {"apple", "banana", "cherry"}
y = {"banana", "mango", "cherry"}
print(x.intersection(y))   # {'banana', 'cherry'}
print(x & y)               # {'banana', 'cherry'} (same thing)

# difference(): items in the first set but NOT in the second
print(x.difference(y))   # {'apple'}
print(x - y)             # {'apple'} (same thing)
print(y - x)             # {'mango'}

# symmetric_difference(): items that are in only ONE of
# the two sets, but not in both
print(x.symmetric_difference(y))   # {'apple', 'mango'}
print(x ^ y)                       # {'apple', 'mango'} (same thing)

# The _update() versions change the first set itself
# instead of making a new set
p = {1, 2, 3, 4}
q = {3, 4, 5}
p.intersection_update(q)
print(p)   # {3, 4}

p = {1, 2, 3, 4}
p.difference_update(q)
print(p)   # {1, 2}

p = {1, 2, 3, 4}
p.symmetric_difference_update(q)
print(p)   # {1, 2, 5}

# Check if one set is inside another set
small = {1, 2}
big = {1, 2, 3, 4}
print(small.issubset(big))      # True (all of small is in big)
print(big.issuperset(small))    # True (big contains all of small)
print(small.isdisjoint({5, 6})) # True (no items in common)

# ------------------------------------------------------------
# Practice:
# Q1: Make a list with some repeated numbers, for example
#     [1, 2, 2, 3, 4, 4, 4, 5]. Turn it into a set to remove
#     the duplicates, then print the set and how many unique
#     numbers there are.
# Q2: Two friends have favourite subjects:
#     friend1 = {"Math", "English", "Physics"}
#     friend2 = {"English", "Biology", "Physics"}
#     Print the subjects both friends like, and the subjects
#     that only friend1 likes.
# ------------------------------------------------------------

# Answer to Q1
marks = [1, 2, 2, 3, 4, 4, 4, 5]
unique_marks = set(marks)
print(unique_marks)        # {1, 2, 3, 4, 5}
print(len(unique_marks))   # 5

# Answer to Q2
friend1 = {"Math", "English", "Physics"}
friend2 = {"English", "Biology", "Physics"}
print(friend1.intersection(friend2))   # {'English', 'Physics'}
print(friend1.difference(friend2))     # {'Math'}
