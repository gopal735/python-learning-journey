"""
============================================================
  CONTROL FLOW
============================================================
if/elif/else, match-case, for loop, while loop, break, continue, for-else, exception handling.

Author  : Shusanta Kumar Paul
GitHub : python-learning-journey
============================================================
"""

# SECTION 7: if-else statement, conditional operators
# 📚 কী শেখা হলো: Program কে condition অনুযায়ী সিদ্ধান্ত নিতে শেখানো।
# মূল ধারণা: > < >= <= == !=, if/elif/else, nested if, and operator
# 💡 কেন দরকার: বয়স check, login validate, grade দেওয়া — যেকোনো real program এই logic ছাড়া চলে না।

# 📚 What you learned: Teaching the program to make decisions based on conditions.
# Key concepts: > < >= <= == !=, if/elif/else, nested if, and operator
# 💡 Why it matters: Age check, login validation, grading — no real program runs without this logic.
# =====================================================
a = 20  # original এ input() এর জায়গায় এখন fixed value (input("enter your age"))
print(a < 18)
print(a > 18)
print(a <= 18)
print(a >= 18)
print(a == 18)
print(a != 18)

if (a > 18):
  print("you can drive")
else:
  print("you cannot drive")

# conditional operator: >, <, >=, <=, ==, !=
appleprice = 234
budget = 200
if (appleprice <= budget):
  print("alexa, add 1kg apple to cart")
else:
  print("alexa, do not add apple to cart card")

# elif statement
num = 5  # original: int(input("enter value of num :"))
if (num < 0):
  print("number is negative")
elif (num == 0):
  print("number is zero")
else:
  print("number is positive")

num = 18
if (num < 0):
  print("the number is negative")
elif (num > 0):
  if (num <= 10):
    print("number between 1-10")
  elif (num > 10 and num <= 20):
    print("number between 11-20")
  else:
    print("number is greater than 20")
else:
  print("number is zero")

# =====================================================

# SECTION 8: match-case statement
# 📚 কী শেখা হলো: Python 3.10 এর switch-case — একটা value কে বিভিন্ন pattern এর সাথে মেলানো।
# মূল ধারণা: match x, case 0, case _ if condition (guard), case _ (default)
# 💡 কেন দরকার: Menu system, command parser, state machine এ অনেকগুলো elif এর চেয়ে match-case পড়তে সহজ।

# 📚 What you learned: Python 3.10's switch-case — matching a value against different patterns.
# Key concepts: match x, case 0, case _ if condition (guard), case _ (default)
# 💡 Why it matters: Menu systems, command parsers, state machines — cleaner than multiple elif chains.
# =====================================================
x = 4  # original: int(input("enter the value of x:"))
# x is the variable to match
match x:
  # if x is 0
  case 0:
    print("x is zero")
  # case with condition
  case 4:
    print("case is 4")
  case _ if x != 90:
    print(x, "is not 90")
  case _ if x != 80:
    print(x, "is not 80")
  case _:
    print(x)

# =====================================================

# SECTION 9: for loops, range, while loop, break, continue
# 📚 কী শেখা হলো: Repetitive কাজ loop দিয়ে করা — Python এর সব ধরনের loop এক section এ।
# মূল ধারণা: for i in seq, range(2,9,2), while True, break, continue, while...else
# 💡 কেন দরকার: List process, multiplication table, user input নেওয়া — loop ছাড়া কোনো real program চলে না।

# 📚 What you learned: Doing repetitive work with loops — all loop types in Python in one section.
# Key concepts: for i in seq, range(2,9,2), while True, break, continue, while...else
# 💡 Why it matters: List processing, multiplication tables, collecting input — no real program works without loops.
# =====================================================
name = "sebastian"
for i in name:
  print(i)
  if (i == "s"):
    print("this is something special")
  if (i == "t"):
    print("this is something special")

# for loop in list
colors = ["red", "green", "blue", "yellow"]
for color in colors:
  print(color)

# range()
for k in range(2, 9, 2):
  print(k)

# while loop - এখানে user input এর জায়গায় fixed condition দিয়ে কাজ চালানো হলো
i = 65
# original: i = int(input("enter the number:"))
# while (i <= 65): i = int(input("enter the number")) ...
# এই loop টা infinite input চাইতো, তাই এখানে শুধু concept টা explain করে রাখা হলো:
print("(এই অংশে আগে user input নিয়ে loop চলতো, এখন static value দিয়ে demo দেখানো হলো)")
print("done with the loop")

# decrementing while loop
count = -5
while (count > 0):
  print(count)
  count = count - 1
else:
  print("i am inside else")  # while এর condition False হলেই else চলে (break না হলে)

# break statement
for i in range(12):
  print("5 x", i + 1, "=", 5 * (i + 1))
  if (i == 9):
    break
print("exited the loop")

# continue statement
for i in range(12):
  if (i == 10):
    print("skip the iteration")
    continue
  print("5 x", i, "=", 5 * (i))

# while True loop with break (counter)
i = 0
while True:
  print(i)
  i = i + 1
  if (i % 100 == 0):
    break

# do-while style loop - original এ user input নিতো (>89 না হওয়া পর্যন্ত)
# এখানে fixed value দিয়ে একবার চালানো হলো
number = 90
print(number)
if not number > 89:
  print("the loop will continue")
else:
  print("the loop will break, number > 89")


# =====================================================

# SECTION 19: for-else, exception handling, custom error
# 📚 কী শেখা হলো: Error কে gracefully handle করা — crash না করে user কে জানানো।
# মূল ধারণা: for...else, try/except/finally, except ValueError as e, raise ValueError('msg')
# 💡 কেন দরকার: User ভুল input দেবে, file না থাকতে পারে — Exception handling ছাড়া production code চলে না।

# 📚 What you learned: Handling errors gracefully — informing the user without crashing.
# Key concepts: for...else, try/except/finally, except ValueError as e, raise ValueError('msg')
# 💡 Why it matters: Users will give wrong input, files may not exist — production code cannot run without exception handling.
# =====================================================
for i in range(6):
  print(i)
  # i == 0 প্রথমবারেই True হবে (range(6) এ প্রথম মান 0)
  if i == 0:
    break
else:
  print("sorry no i")


# exception handling - multiplication table
a = 5  # original: int(input("enter the number:"))
print(f"the multiplication table of {a}:")
try:
  for i in range(1, 11):
    print(f"{a}X{i}={a*i}")
except ValueError as a:
  # "ValueError as a" মানে হল, যখন ValueError ঘটে তখন তার তথ্য 'a' ভ্যারিয়েবলে রাখা হবে,
  # যাতে error এর message পরবর্তীতে দেখা যায়
  print("Invalid input.")
  print("Some important lines of code.")
  print("End of program.")


# finally keyword - example 1
try:
  l = [1, 2, 3, 4]
  i = 2  # original: int(input("enter the index: "))
  print(l[i])
except IndexError:
  print("Index is out of range.")
except ValueError:
  # user যদি number এর বদলে "abc"/"ten" দেয় তাহলে এটা চলবে
  print("Please enter a valid integer index.")
except:
  print("Some unknown error occurred.")
  print("End of program.")


# finally keyword - example 2
try:
  l = [1, 2, 3, 4]
  i = 1  # original: int(input("enter the index"))
  print(l[i])
except:
  print("some important lines of code")
finally:
  print("i am always executed")


# custom error - ValueError raise করা
a = 7  # original: int(input("enter the number between 5 and 9:"))
if (a < 5 or a > 9):
  raise ValueError("value should be between 5 and 9")


# custom error - example 2
a = "7"  # original: input("Enter the value between 5 and 9 : ")
if (a == "quite"):
  print("Thank You")
elif (int(a) < 5 or int(a) > 9):
  raise ValueError("The given item is invalid")
print("Thank You\nHave a Great Day")


# =====================================================

# SECTION 20: short-hand if-else, enumerate
# 📚 কী শেখা হলো: Ternary operator (single-line if-else) এবং enumerate দিয়ে index+value একসাথে।
# মূল ধারণা: print('A') if a>b else print('B'), enumerate(marks, start=1), for index, mark in enumerate
# 💡 কেন দরকার: Compact code, rank list, leaderboard, progress tracking — enumerate সবচেয়ে Pythonic উপায়।

# 📚 What you learned: Ternary operator (single-line if-else) and enumerate for index+value together.
# Key concepts: print('A') if a>b else print('B'), enumerate(marks, start=1), for index, mark in enumerate
# 💡 Why it matters: Compact code, rank lists, leaderboards, progress tracking — enumerate is the most Pythonic way.
# =====================================================
a = 330
b = 3003
print("A") if a > b else print("=") if a == b else print("that is right")

# enumerate function
marks = [12, 56, 32, 98, 12, 45, 1, 4]
for index, mark in enumerate(marks, start=1):
  print(index, mark)
  if (index == 3):
    print("great job!")


# =====================================================
