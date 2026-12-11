# ============================================================
# Topic 14: Python Dictionaries
# ============================================================
# A dictionary stores data as key:value pairs in one variable.
# Dictionaries are:
# - Ordered: items keep the order in which they were added.
# - Changeable: you can add, change and remove items.
# - No duplicate keys: each key can appear only once. If you
#   use the same key again, the new value replaces the old one.
# A dictionary is written with curly brackets { }, and each
# item is written as key: value.
# Dictionaries are useful when each value needs a name, for
# example a student's name, age and favourite subject.

# Create a dictionary
student = {
    "name": "Adnan",
    "age": 21,
    "subject": "Computer Science"
}
print(student)

# Get a value by using its key
print(student["name"])      # Adnan
print(student["age"])       # 21

# get() also returns a value, but it gives None instead of
# an error when the key does not exist
print(student.get("subject"))   # Computer Science
print(student.get("city"))      # None

# Dictionary length: how many key:value pairs there are
print(len(student))     # 3
print(type(student))    # <class 'dict'>

# A dictionary can hold different data types
profile = {"name": "Adnan", "age": 21, "student": True, "cgpa": 3.75}
print(profile)

# You can also make a dictionary with the dict() constructor
car = dict(brand="Toyota", model="Corolla", year=2020)
print(car)

# keys() gives all the keys
print(student.keys())

# values() gives all the values
print(student.values())

# items() gives each key:value pair as a tuple
print(student.items())

# Check if a key exists with "in"
print("name" in student)    # True
print("city" in student)    # False

# Change a value by using its key
student["age"] = 22
print(student["age"])   # 22

# update() can change an existing item or add a new one
student.update({"age": 23, "city": "Dhaka"})
print(student)

# Add a new item directly
student["university"] = "UIU"
print(student)

# pop() removes an item by its key and returns its value
removed_city = student.pop("city")
print(removed_city)     # Dhaka
print(student)

# popitem() removes the last added item
last_item = student.popitem()
print(last_item)
print(student)

# del removes an item by its key
temp = {"a": 1, "b": 2, "c": 3}
del temp["b"]
print(temp)     # {'a': 1, 'c': 3}

# clear() empties the dictionary
temp.clear()
print(temp)     # {}

# Loop through the keys
for key in student:
    print(key)

# Loop through the values
for value in student.values():
    print(value)

# Loop through keys and values together
for key, value in student.items():
    print(key, ":", value)

# Copy a dictionary with copy()
student_copy = student.copy()
student_copy["name"] = "Rahim"
print(student["name"])        # Adnan (original is unchanged)
print(student_copy["name"])   # Rahim

# A dictionary can contain other dictionaries (nested)
family = {
    "child1": {"name": "Rahim", "age": 10},
    "child2": {"name": "Karim", "age": 8}
}
print(family["child1"]["name"])   # Rahim
print(family["child2"]["age"])    # 8

# setdefault() returns a value if the key exists. If the key
# does not exist, it adds the key with the given value.
settings = {"theme": "dark"}
print(settings.setdefault("theme", "light"))    # dark
print(settings.setdefault("language", "en"))    # en
print(settings)

# ------------------------------------------------------------
# Practice:
# Q1: Make a dictionary for a book with the keys "title",
#     "author" and "pages". Print the title, then add a new
#     key "year" and print the whole dictionary.
# Q2: Given marks = {"Math": 85, "English": 78, "Physics": 92},
#     print each subject with its mark, then print how many
#     subjects there are.
# ------------------------------------------------------------

# Answer to Q1
book = {"title": "Python Basics", "author": "Adnan", "pages": 250}
print(book["title"])
book["year"] = 2026
print(book)

# Answer to Q2
marks = {"Math": 85, "English": 78, "Physics": 92}
for subject, mark in marks.items():
    print(subject, ":", mark)
print(len(marks))   # 3
