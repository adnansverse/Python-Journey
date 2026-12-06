# ============================================================
# Topic 11: Python Lists
# ============================================================
# A list is a collection of items in one variable.
# Lists are:
# - Ordered: the items keep the order you put them in.
# - Changeable: you can add, change and remove items.
# - Allow duplicates: the same value can appear many times.
# A list is written with square brackets [ ], and the items
# are separated by commas.
# Lists can hold different types of values at the same time.

# Create a list
fruits = ["apple", "banana", "cherry"]
print(fruits)   # ['apple', 'banana', 'cherry']

numbers = [1, 5, 10, 15, 20]
print(numbers)  # [1, 5, 10, 15, 20]

mixed = ["Adnan", 21, True, 3.5]
print(mixed)    # ['Adnan', 21, True, 3.5]

# List length: how many items are in the list
print(len(fruits))   # 3

# Access items by index (counting starts at 0)
print(fruits[0])    # apple  (the first item)
print(fruits[1])    # banana (the second item)
print(fruits[2])    # cherry (the third item)

# Negative indexing: -1 is the last item, -2 the second last
print(fruits[-1])   # cherry
print(fruits[-2])   # banana

# Range of indexes: a slice gives a new list from part of it
print(fruits[0:2])  # ['apple', 'banana']  (index 0 and 1)
print(fruits[:2])   # ['apple', 'banana']  (from the start)
print(fruits[1:])   # ['banana', 'cherry'] (to the end)

# Check if an item is in the list
print("banana" in fruits)       # True
print("mango" in fruits)        # False
print("mango" not in fruits)    # True

# Change an item value
fruits[1] = "mango"
print(fruits)   # ['apple', 'mango', 'cherry']

# Change a range of items
fruits[0:2] = ["orange", "kiwi"]
print(fruits)   # ['orange', 'kiwi', 'cherry']

# Add items: append() adds one item at the end
fruits.append("grape")
print(fruits)   # ['orange', 'kiwi', 'cherry', 'grape']

# insert() adds one item at a chosen position
fruits.insert(1, "banana")
print(fruits)   # ['orange', 'banana', 'kiwi', 'cherry', 'grape']

# extend() adds all items from another list
more_fruits = ["melon", "papaya"]
fruits.extend(more_fruits)
print(fruits)   # ['orange', 'banana', 'kiwi', 'cherry', 'grape', 'melon', 'papaya']

# Remove items: remove() removes the first item with that value
fruits.remove("kiwi")
print(fruits)   # ['orange', 'banana', 'cherry', 'grape', 'melon', 'papaya']

# pop() removes the item at an index (last item if no index given)
fruits.pop()    # removes 'papaya'
print(fruits)   # ['orange', 'banana', 'cherry', 'grape', 'melon']
fruits.pop(0)   # removes 'orange'
print(fruits)   # ['banana', 'cherry', 'grape', 'melon']

# del removes an item by index, or the whole list
del fruits[0]   # removes 'banana'
print(fruits)   # ['cherry', 'grape', 'melon']

# clear() removes all items, but keeps the empty list
fruits.clear()
print(fruits)   # []

# Loop through a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Loop with the index number too
for i in range(len(fruits)):
    print(i, fruits[i])

# List comprehension: a short way to make a new list
# [expression for item in list if condition]
numbers = [1, 2, 3, 4, 5, 6]
squares = [n * n for n in numbers]
print(squares)   # [1, 4, 9, 16, 25, 36]

even = [n for n in numbers if n % 2 == 0]
print(even)      # [2, 4, 6]

# Sort a list: sort() changes the list, sorted() makes a new one
scores = [85, 40, 95, 60]
scores.sort()
print(scores)   # [40, 60, 85, 95]

scores.sort(reverse=True)
print(scores)   # [95, 85, 60, 40]

# Copy a list: copy() or list() makes a real copy
list1 = [1, 2, 3]
list2 = list1.copy()
list2.append(4)
print(list1)   # [1, 2, 3]     (list1 did not change)
print(list2)   # [1, 2, 3, 4]

# Join two lists: + makes a new list, extend() adds to one
a = [1, 2, 3]
b = [4, 5, 6]
c = a + b
print(c)   # [1, 2, 3, 4, 5, 6]

# Other useful list methods
nums = [3, 1, 4, 1, 5]
print(nums.count(1))   # 2 (how many times 1 appears)
print(nums.index(4))   # 2 (the index of the first 4)
nums.reverse()
print(nums)   # [5, 1, 4, 1, 3]

# ------------------------------------------------------------
# Practice:
# Q1: Make a list of your 5 favourite foods. Print the first
#     item, the last item, and how many foods are in the list.
#     Then add one more food to the end and remove the second
#     food from the list.
# Q2: Make a list of the numbers 1 to 10. Use list
#     comprehension to make a new list of only the even
#     numbers, then print the new list sorted in reverse order.
# ------------------------------------------------------------

# Answer to Q1
foods = ["biryani", "pizza", "fuchka", "mango", "ice cream"]
print(foods[0])    # biryani
print(foods[-1])   # ice cream
print(len(foods))  # 5
foods.append("chocolate")
foods.remove(foods[1])   # removes 'pizza'
print(foods)   # ['biryani', 'fuchka', 'mango', 'ice cream', 'chocolate']

# Answer to Q2
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = [n for n in numbers if n % 2 == 0]
even_numbers.sort(reverse=True)
print(even_numbers)   # [10, 8, 6, 4, 2]
