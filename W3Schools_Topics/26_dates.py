# ============================================================
# Topic 26: Dates
# ============================================================
# Python does not have a built-in date type of its own.
# Instead, we import the datetime module to work with
# dates and times.
#
# The datetime module has classes like date, time and
# datetime. The datetime class contains both a date and
# a time together.

# Getting the current date and time
# datetime.now() gives us the current local date and time.
import datetime

now = datetime.datetime.now()
print(now)

# Reading parts of a date
# A datetime object has properties like year, month and
# day that we can read one by one.
print(now.year)
print(now.month)
print(now.day)

# Creating a date ourselves
# We can create a datetime object with the datetime()
# constructor. It needs year, month and day. Hour, minute
# and second are optional.
birthday = datetime.datetime(2005, 5, 17)
print(birthday)

# Formatting a date with strftime()
# The strftime() method turns a date into a readable
# string. We give it format codes to say how we want
# the date to look.
#
# Some common format codes:
#   %Y - year with century, like 2026
#   %m - month as a number, 01 to 12
#   %d - day of the month, 01 to 31
#   %A - full weekday name, like Saturday
#   %B - full month name, like December
#   %H - hour in 24-hour format, 00 to 23
#   %M - minute, 00 to 59
#   %S - second, 00 to 59
#   %p - AM or PM
#   %I - hour in 12-hour format, 01 to 12
print(now.strftime("%A"))
print(now.strftime("%B"))
print(now.strftime("%d-%m-%Y"))
print(now.strftime("%I:%M %p"))

# Using date only
# If we only need the date, without the time, we can use
# the date class. date.today() gives today's date.
today = datetime.date.today()
print(today)
print(today.strftime("%A, %d %B %Y"))

# ============================================================
# Practice
# ============================================================

# Practice 1: Create a datetime object for 1 January 2027
# and print its weekday name using strftime() with %A.
new_year = datetime.datetime(2027, 1, 1)
print(new_year.strftime("%A"))

# Practice 2: Print today's date in the format
# day/month/year, for example 26/12/2026.
print(today.strftime("%d/%m/%Y"))
