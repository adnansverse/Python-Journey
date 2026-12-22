# ============================================================
# Topic 22: Iterators
# ============================================================
# An iterator is an object that contains a countable number
# of values, which means you can traverse through all the
# values, one by one.
#
# In Python, an iterator is an object which implements the
# iterator protocol, which consists of the methods
# __iter__() and __next__().
#
# Lists, tuples, dictionaries and sets are all iterable
# objects. They are iterable containers from which you can
# get an iterator. All these objects have an iter() method
# which is used to get an iterator.

# Iterator vs Iterable
# A list is iterable, but it is not an iterator itself.
# We use iter() to get an iterator from it, and then
# next() to get the values one by one.
fruits = ("apple", "banana", "cherry")
my_it = iter(fruits)

print(next(my_it))   # apple
print(next(my_it))   # banana
print(next(my_it))   # cherry

# Strings are iterable objects too, and can return an
# iterator.
my_str = "Python"
my_it = iter(my_str)

print(next(my_it))   # P
print(next(my_it))   # y
print(next(my_it))   # t

# Looping through an iterator
# We can also use a for loop to iterate through an iterable
# object. The for loop actually creates an iterator object
# and executes the next() method for each loop.
for fruit in fruits:
    print(fruit)

for letter in "Hi":
    print(letter)

# Create an iterator
# To create an object/class as an iterator you have to
# implement the methods __iter__() and __next__() to your
# object.
#
# __iter__() acts similar to __init__(), you can do
# operations (initializing etc.), but must always return
# the iterator object itself.
#
# __next__() also allows you to do operations, and must
# return the next item in the sequence.
class MyNumbers:
    def __iter__(self):
        self.a = 1
        return self

    def __next__(self):
        x = self.a
        self.a += 1
        return x


my_class = MyNumbers()
my_iter = iter(my_class)

print(next(my_iter))   # 1
print(next(my_iter))   # 2
print(next(my_iter))   # 3
print(next(my_iter))   # 4
print(next(my_iter))   # 5

# StopIteration
# In the example above, the iteration could continue
# forever if you had enough next() statements, or if it
# was used in a for loop.
#
# To prevent the iteration to go on forever, we can use
# the StopIteration statement.
#
# In the __next__() method, we can add a terminating
# condition to raise an error if the iteration is done a
# specified number of times.
class MyNumbersLimited:
    def __iter__(self):
        self.a = 1
        return self

    def __next__(self):
        if self.a <= 5:
            x = self.a
            self.a += 1
            return x
        else:
            raise StopIteration


my_class = MyNumbersLimited()
my_iter = iter(my_class)

for x in my_iter:
    print(x)   # prints 1, 2, 3, 4, 5 and then stops

# ------------------------------------------------------------
# Practice:
# Q1: Make a list of 3 subjects. Get an iterator from it
#     with iter(), and print the subjects one by one
#     using next().
# Q2: Create an iterator class "Countdown" that starts
#     from 3 and counts down to 1, then stops using
#     StopIteration. Loop through it with a for loop
#     and print each number.
# ------------------------------------------------------------

# Answer to Q1
subjects = ["Math", "English", "Science"]
subject_it = iter(subjects)

print(next(subject_it))   # Math
print(next(subject_it))   # English
print(next(subject_it))   # Science

# Answer to Q2
class Countdown:
    def __iter__(self):
        self.n = 3
        return self

    def __next__(self):
        if self.n >= 1:
            x = self.n
            self.n -= 1
            return x
        else:
            raise StopIteration


for number in Countdown():
    print(number)   # prints 3, 2, 1 and then stops
