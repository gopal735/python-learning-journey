"""
============================================================
  FUNCTIONS
============================================================
def, *args, default args, return, lambda, map, filter, reduce, recursion, docstring, global/local scope.

Author  : Shusanta Kumar Paul
GitHub : python-learning-journey
============================================================
"""

# 🖥️ নোট: নিচে প্রতিটা কোড ব্লকের পরে "✅ OUTPUT" কমেন্ট যোগ করা হয়েছে —
# এই স্ক্রিপ্ট (python3 filename.py) রান করলে ঠিক যা প্রিন্ট হয়, তাই। GitHub-এ
# কোড না চালিয়েই ফলাফল বোঝার জন্য এটা রাখা হয়েছে (আসলে রান করে যাচাই করা)।
#
# 🖥️ NOTE: A "✅ OUTPUT" comment is added after every code block below — this is
# the exact printed result of running this script (python3 filename.py). It's
# here so anyone reading it on GitHub can see the result without running it
# themselves (verified by actually executing the script).

# SECTION 10: Functions - basic, return, *args, default args
# 📚 কী শেখা হলো: Function এর বিভিন্ন রূপ — সাধারণ, default parameter, keyword argument।
# মূল ধারণা: def func(a,b), pass, default value (a=9), keyword arg (b=9), *args tuple
# 💡 কেন দরকার: Default argument দিয়ে optional parameter — ML এ model(lr=0.01, epochs=100) এই pattern এই।

# 📚 What you learned: Different forms of functions — plain, default parameters, keyword arguments.
# Key concepts: def func(a,b), pass, default value (a=9), keyword arg (b=9), *args as tuple
# 💡 Why it matters: Default args allow optional parameters — in ML, model(lr=0.01, epochs=100) uses this exact pattern.
# =====================================================
def calculate_mean(a, b):
  mean = (a * b) / (a + b)
  print(mean)


def isgreater(a, b):
  if (a > b):
    print("the first number is greater")
  else:
    print("the second number is greater or equal")


a = 9
b = 8
isgreater(a, b)
calculate_mean(a, b)
c = 8
d = 7
isgreater(c, d)
calculate_mean(c, d)
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# the first number is greater
# 4.235294117647059
# the first number is greater
# 3.7333333333333334
# ----------------------------------------------------


# function with default argument
def average(a=9, b=1):
  print("the average is", (a + b) / 2)


average(4, 6)
average(b=9)
average(b=9, a=21)
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# the average is 5.0
# the average is 9.0
# the average is 15.0
# ----------------------------------------------------


# =====================================================

# SECTION 12: Functions - *args (variable arguments)
# 📚 কী শেখা হলো: *args দিয়ে যেকোনো সংখ্যার argument, return দিয়ে value ফেরত পাওয়া।
# মূল ধারণা: def func(*numbers) tuple হিসেবে আসে, len(numbers), return total/len
# 💡 কেন দরকার: print() নিজেই *args ব্যবহার করে — AI function এ variable layers/neurons দিতে এই pattern লাগে।

# 📚 What you learned: Accepting any number of arguments with *args, returning a value with return.
# Key concepts: def func(*numbers) receives a tuple, len(numbers), return total/len
# 💡 Why it matters: print() itself uses *args — in AI functions, passing variable layers/neurons uses this pattern.
# =====================================================
def name(fname, mname="john", lname="watson"):
  print("hello", fname, mname, lname)


name("alice", "marie", "curie")
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# hello alice marie curie
# ----------------------------------------------------


# *args দিয়ে অসংখ্য argument নেওয়া যায়, এবং এটাকে tuple হিসেবে treat করে
def average_print(*numbers):
  total = 0
  for i in numbers:
    total = total + i
  print("average is:", total / len(numbers))


average_print(5, 6, 7)
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# average is: 6.0
# ----------------------------------------------------


# return method - *args + return
def average(*numbers):
  total = 0
  for i in numbers:
    total = total + i
  return total / len(numbers)


c = average(5, 6, 7, 1)
print(c)
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# 4.75
# ----------------------------------------------------


# =====================================================

# SECTION 16: docstring, recursion, fibonacci
# 📚 কী শেখা হলো: Function documentation, function নিজেকে call করা, Fibonacci series।
# মূল ধারণা: '''docstring''', func.__doc__, base case, factorial(n)=n*factorial(n-1), fibonacci(n)=fib(n-1)+fib(n-2)
# 💡 কেন দরকার: Recursion দিয়ে tree traversal, backtracking — AI এ Decision Tree, search algorithm এ এটা লাগে।

# 📚 What you learned: Function documentation, a function calling itself, and the Fibonacci series.
# Key concepts: '''docstring''', func.__doc__, base case, factorial(n)=n*factorial(n-1), fibonacci(n)=fib(n-1)+fib(n-2)
# 💡 Why it matters: Recursion powers tree traversal, backtracking — Decision Trees and search algorithms in AI use this.
# =====================================================
def square(n):
  '''takes in a number n, returns the square of n'''
  print(n**2)


square(5)
print(square.__doc__)
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# 25
# takes in a number n, returns the square of n
# ----------------------------------------------------


# RECURSION - factorial
def factorial(n):
  if (n == 0 or n == 1):
    return 1
  else:
    return n * factorial(n - 1)


print(factorial(3))
print(factorial(4))
print(factorial(5))
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# 6
# 24
# 120
# ----------------------------------------------------


# fibonacci series
def fibonacci(n):
  if (n == 0):
    return 0
  elif (n == 1):
    return 1
  else:
    return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(6))
print(fibonacci(7))
print(fibonacci(8))
print(fibonacci(9))
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# 8
# 13
# 21
# 34
# ----------------------------------------------------


# =====================================================

# SECTION 25: lambda function, map, filter, reduce
# lambda-এর কাজ এক লাইনে ছোট Function বানানো।
# 📚 কী শেখা হলো: Functional programming — ছোট function, list transformation, single value তে combine।
# মূল ধারণা: lambda x: x*2, map(func,list) সবগুলোতে apply, filter(func,list) condition, reduce(lambda x,y: x+y, list)
# 💡 কেন দরকার: Data pipeline, PyTorch/TF preprocessing, sort key — lambda ছাড়া এগুলো verbose হয়ে যায়।

#"Lambda is used to create small, one-line functions."
# 📚 What you learned: Functional programming — small functions, list transformation, combining into a single value.
# Key concepts: lambda x: x*2, map(func,list) applies to all, filter(func,list) by condition, reduce(lambda x,y: x+y, list)
# 💡 Why it matters: Data pipelines, PyTorch/TF preprocessing, sort keys — without lambda these become verbose quickly.
# =====================================================
def double_func(x):
  return x * 2


double = lambda x: x * 2
print(double(5))
# ✅ OUTPUT: 10

cube = lambda x: x * x * x
print(cube(3))
# ✅ OUTPUT: 27

avg = lambda x, y, z: (x + y + z) / 3
print(avg(3, 5, 6))
# ✅ OUTPUT: 4.666666666666667


# map
def cube(x):
  return x * x * x


print(cube(3))
l = [1, 2, 3, 4, 5, 6]
newl = list(map(cube, l))  # function টা list এর প্রতিটা উপাদানে apply করে নতুন list বানায়
print(newl)
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# 27
# [1, 8, 27, 64, 125, 216]
# ----------------------------------------------------


# filter
def filter_function(a):
  return a > 4


newnewl = list(filter(filter_function, l))  # filter একটা condition নেয়, condition true হওয়া elements রাখে
print(newnewl)
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# [5, 6]
# ----------------------------------------------------


# reduce
from functools import reduce
numbers = [1, 2, 3, 4, 5, 6, 7]
total_sum = reduce(lambda x, y: x + y, numbers)
# reduce লিস্টের উপাদানগুলোকে একে একে combine করে (যেমন: যোগ, গুণ) একটা single ফলাফল দেয়
print(total_sum)
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# 28
# ----------------------------------------------------


# =====================================================

# SECTION 26: is vs ==, __main__, os module notes
# 📚 কী শেখা হলো: Python এর দুই ধরনের equality check, script কখন সরাসরি চলে বনাম import হয়।
# মূল ধারণা: is (memory address) vs == (value), if __name__=='__main__', os.getcwd() mkdir listdir
# 💡 কেন দরকার: __main__ check না করলে import এর সময় অনাকাঙ্ক্ষিত code চলে। is ব্যবহার হয় None check এ।

# 📚 What you learned: Two types of equality checks in Python, when a script runs directly vs when it's imported.
# Key concepts: is (memory address) vs == (value), if __name__=='__main__', os.getcwd() mkdir listdir
# 💡 Why it matters: Without __main__ check, unwanted code runs on import. is is used for None checks to avoid bugs.
# =====================================================
a = 4
b = "4"
print(a is b)   # is - object এর memory address তুলনা করে
print(a == b)   # == - value তুলনা করে
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# False
# False
# ----------------------------------------------------


# if __name__ == "__main__"
def welcome2():
  print("this function runs only when the script is executed directly")


# এই অংশটি check করে যদি script সরাসরি run হয় (অন্য ফাইল থেকে import না হয়ে),
# তখন welcome2() ফাংশনটি call হবে
if __name__ == "__main__":
  welcome2()
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# this function runs only when the script is executed directly
# ----------------------------------------------------


# os module notes (reference হিসেবে রাখা হলো):
# import os
# print(os.getcwd())                 # get current working directory
# os.mkdir("myfolder")                # create a directory
# if not os.path.exists("myfolder"):
#     os.mkdir("myfolder")
# for i in range(0, 10):
#     os.mkdir(f"myfolder/day{i+1}")  # create multiple directory
# for i in range(0, 10):
#     os.rename(f"myfolder/day{i+1}", f"myfolder/renamed{i+1}")
# folder = os.listdir("myfolder")     # folder এর ভিতরের file list দেখায়
# print(folder)
# for f in folder:
#     print(os.listdir(f"myfolder/{f}"))  # folder এর ভিতরের file দেখায়
# os.makedirs("myfolder/subfolder")   # subdirectory সহ folder তৈরি
# os.rename("myfolder", "myfolder2")  # rename a directory
# print(os.path.exists("myfolder2"))  # check if directory exists
# print(dir(os))                      # list all functions in os module
# os.chdir("myfolder")                # change directory


# =====================================================

# SECTION 27: local and global variables, globals()
# 📚 কী শেখা হলো: Variable এর scope — কোথায় তৈরি, কোথায় access যায়, global কীভাবে function এ পরিবর্তন হয়।
# মূল ধারণা: local (function এর ভেতরে), global (বাইরে), global x keyword, globals()['a']=23
# 💡 কেন দরকার: Global এর অতিরিক্ত ব্যবহার bug তৈরি করে — বুঝতে হবে কখন global, কখন return ভালো।

# 📚 What you learned: Variable scope — where it's created, where it can be accessed, how to modify global inside a function.
# Key concepts: local (inside function), global (outside), global x keyword, globals()['a']=23
# 💡 Why it matters: Overusing globals causes bugs — understand when to use global vs when return is the better choice.
# =====================================================
x = 10


def my_function():
  global x
  x = 4   # global ভ্যারিয়েবল x এর মান পরিবর্তন হবে
  y = 5   # local ভ্যারিয়েবল y তৈরি হবে
  print(y)


my_function()
print(x)  # x এর নতুন মান প্রিন্ট হবে (যা ৪)
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# 5
# 4
# ----------------------------------------------------

# globals()
a = 17
b = 23
c = 56


def update_global_a():
  a = 16
  globals()['a'] = 23  # globals() দিয়ে runtime এ global variable modify/access করা যায়
  print(a)


update_global_a()
print(a)
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# 16
# 23
# 💡 কেন এমন: function এর ভেতরে "a = 16" লাইন থাকায় Python ঐ 'a' কে পুরো function জুড়ে
# local ধরে নেয়, তাই ভেতরের print(a) local 16-ই দেখায়; globals()['a']=23 শুধু বাইরের
# global 'a' বদলায়, যেটা function শেষ হওয়ার পর print(a) এ 23 হিসেবে দেখা যায়।
# ----------------------------------------------------


# =====================================================
