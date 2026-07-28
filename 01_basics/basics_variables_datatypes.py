"""
============================================================
  BASICS — VARIABLES & DATA TYPES
============================================================
print(), variables, data types (int, str, bool, list, dict, tuple, complex), basic arithmetic, type conversion.

Author  : Shusanta Kumar Paul
GitHub : python-learning-journey
============================================================
"""

# SECTION 1: Basics - print, variables, data types
# 📚 কী শেখা হলো: print() দিয়ে output, variable এ data রাখা, int/str/bool/list/dict চেনা।
# মূল ধারণা: print(), sep/end, type(), complex, list, tuple, dict
# 💡 কেন দরকার: সব programming এর ভিত্তি — এগুলো ছাড়া একটা লাইনও লেখা সম্ভব না।

# 📚 What you learned: print() for output, storing data in variables, recognizing int/str/bool/list/dict.
# Key concepts: print(), sep/end, type(), complex, list, tuple, dict
# 💡 Why it matters: The foundation of all programming — you can't write a single line without these.
# =====================================================
print("Hello World")
print("hello world")
print("my name is\nAlice")
# eta run korle output ashe:
# Hello World
# hello world
# my name is
# Alice

# next part
print("hey", 9, 7, sep="~", end="009")
print()
print("Alice")
# output:
# hey~9~7009
# Alice

a = complex(6, 9)
print(a)
b = "Alice"
c = True
print(b)
print("the type of a is", type(a))
print("the type of b is", type(b))
print("the type of c is", type(c))
# output:
# (6+9j)
# Alice
# the type of a is <class 'complex'>
# the type of b is <class 'str'>
# the type of c is <class 'bool'>

list1 = [8, 4, 6, [4, 7], ["apple", "banana"]]
print(list1)
tuple1 = (("apple", "banana", "lion", "monkey"))
print(tuple1)
dict1 = {"name": "Alice", "age": 18, "canvote": True}
print(dict1)
# ei block run korle:
# [8, 4, 6, [4, 7], ['apple', 'banana']]
# ('apple', 'banana', 'lion', 'monkey')
# {'name': 'Alice', 'age': 18, 'canvote': True}

# next part - basic arithmetic
a = 50
b = 3
print("the value of", a, "+", b, "is:", a + b)
print("the value of", a, "-", b, "is:", a - b)
print("the value of", a, "*", b, "is:", a * b)
# output:
# the value of 50 + 3 is: 53
# the value of 50 - 3 is: 47
# the value of 50 * 3 is: 150

# excersize - string to int conversion and sum
string = "15"
number = 7
string_number = int(string)
total_sum_str = number + string_number
print("the sum of both num is:", total_sum_str)
# output: the sum of both num is: 22

# =====================================================

# SECTION 2: time module - basic timestamp
# 📚 কী শেখা হলো: time.strftime() দিয়ে বর্তমান সময় নির্দিষ্ট format এ বের করা।
# মূল ধারণা: time.strftime('%H:%M:%S'), format codes %H %M %S
# 💡 কেন দরকার: App এ timestamp দেখানো, log করা, time-based logic — সবখানে লাগে।

# 📚 What you learned: Using time.strftime() to get the current time in a specific format.
# Key concepts: time.strftime('%H:%M:%S'), format codes %H %M %S
# 💡 Why it matters: Displaying timestamps in apps, logging, time-based logic — needed everywhere.
# =====================================================
import time

timestap = time.strftime('%H:%M:%S')
print(timestap)
timestap = time.strftime('%H')
print(timestap)
timestap = time.strftime('%M')
print(timestap)
timestap = time.strftime('%S')
print(timestap)
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট) — এই ৪ লাইনের output সময়ের উপর নির্ভরশীল, তাই তুমি রান করলে
# ভিন্ন সময় দেখাবে। নিচেরটা যখন এই ফাইল রান করে টেস্ট করা হয়েছিল তখনকার output:
# 18:07:33
# 18
# 07
# 33
# ----------------------------------------------------

# create a program capable of displaying questions to the user like kbc
# use list data type to store the questions and their correct answer
# display the final amount the person is taking home after playing the game


# =====================================================

# SECTION 3: Calculator function (with choice parameter)
# 📚 কী শেখা হলো: Function তৈরি করে condition অনুযায়ী বিভিন্ন কাজ করানো।
# মূল ধারণা: def func(params), if/elif/else, return, ZeroDivisionError এড়ানো
# 💡 কেন দরকার: Code কে reusable অংশে ভাগ করার concept — বারবার না লিখে call করাই যথেষ্ট।

# 📚 What you learned: Creating a function that performs different operations based on a condition.
# Key concepts: def func(params), if/elif/else, return, avoiding ZeroDivisionError
# 💡 Why it matters: The concept of splitting code into reusable pieces — call instead of rewriting.
# =====================================================
def calculator(choice, num1=0, num2=0):
  print("Welcome to the calculator")
  if choice == 5:
    print("Thank you for using the calculator")
    return
  elif choice == 1:
    result = num1 + num2
    print("The sum of", num1, "and", num2, "is", result)
  elif choice == 2:
    result = num1 - num2
    print("The difference of", num1, "and", num2, "is", result)
  elif choice == 3:
    result = num1 * num2
    print("The product of", num1, "and", num2, "is", result)
  elif choice == 4:
    if num2 != 0:
      result = num1 / num2
      print("The division of", num1, "by", num2, "is", result)
    else:
      print("Cannot divide by zero")


# calculator function কে call করে দেখা হলো (demo)
calculator(1, 10, 5)
calculator(4, 10, 0)
# ei block run korle:
# Welcome to the calculator
# The sum of 10 and 5 is 15
# Welcome to the calculator
# Cannot divide by zero


# =====================================================
