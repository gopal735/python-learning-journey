"""
============================================================
  STRINGS
============================================================
String indexing, slicing, all built-in string methods, f-string formatting.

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

# SECTION 4: Multiline string + indexing + for loop + while loop
# 📚 কী শেখা হলো: Triple quote string, character access by index, loop দিয়ে iterate করা।
# মূল ধারণা: '''...''', name[0], for char in name, while count < 5
# 💡 কেন দরকার: Text processing, password validation, word count — সব জায়গায় এটা লাগে।

# 📚 What you learned: Triple-quote strings, accessing characters by index, iterating with loops.
# Key concepts: '''...''', name[0], for char in name, while count < 5
# 💡 Why it matters: Text processing, password validation, word count — this is used everywhere.
# =====================================================
name = '''Learning Python
status="in progress
keep going '''

print(name[0])
print(name[1])
print(name[2])
print(name[3])
print(name[4])
print(name[5])
print(name[6])
print(name[7])
print(name[8])
# print(name[100]) -> এটা IndexError দিবে কারন string এর length এর বাইরে index access করা হচ্ছে
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# L
# e
# a
# r
# n
# i
# n
# g
#   <- (space char, index 8)
# ----------------------------------------------------

print("lets use a for loop \n")
for character in name:
  print(character)
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# lets use a for loop
# (empty line)
# L
# e
# a
# r
# n
# i
# n
# g
#   <- (space)
# P
# y
# t
# h
# o
# n
# (empty line — এটা string-এর ভেতরের আসল '\n' character, নিজেই একটা character হিসেবে print হয়েছে)
# (empty line — print() নিজেও একটা newline যোগ করে, তাই একটা '\n' character-এর জন্য ২টা blank line আসে)
# s
# t
# a
# t
# u
# s
# =
# "
# i
# n
#   <- (space)
# p
# r
# o
# g
# r
# e
# s
# s
# (empty line)
# (empty line)
# k
# e
# e
# p
#   <- (space)
# g
# o
# i
# n
# g
#   <- (space, শেষ trailing space)
# ----------------------------------------------------

# next part - while loop
count = 0
while count < 5:
  print(count)
  count = count + 1
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# 0
# 1
# 2
# 3
# 4
# ----------------------------------------------------

# =====================================================

# SECTION 5: String slicing
# 📚 কী শেখা হলো: String এর নির্দিষ্ট অংশ [start:end] দিয়ে কাটা এবং built-in method ব্যবহার।
# মূল ধারণা: fruit[0:4], fruit[-3:-1], .upper() .lower() .strip() .replace() .split()
# 💡 কেন দরকার: User input clean করা, email থেকে domain বের করা, text format করতে slicing অপরিহার্য।

# 📚 What you learned: Cutting specific parts of a string with [start:end] and using built-in methods.
# Key concepts: fruit[0:4], fruit[-3:-1], .upper() .lower() .strip() .replace() .split()
# 💡 Why it matters: Cleaning user input, extracting domains from emails, formatting text — slicing is essential.
# =====================================================
names = "Alice"
print(names[0:5])
print(len(names))
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# Alice
# 5
# ----------------------------------------------------

fruit = "mango"
len1 = len(fruit)
print(len1)
print(fruit[0:4])
print(fruit[1:4])
print(fruit[:4])
print(fruit[0:-3])
print(fruit[-3:-1])
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# 5
# mang
# ang
# mang
# ma
# ng
# ----------------------------------------------------

nm = "Diana"
print(nm[:-4])
print(nm[-4:-2])
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# D
# ia
# ----------------------------------------------------

# strings are immutable
a = "Alice Bob"
print(len(a))
print(a.upper())
print(a.lower())
b = "welcome to the console!!!"
print(b.strip("!"))
print(a.replace("Alice", "Carol"))
print(a.split(" "))
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# 9
# ALICE BOB
# alice bob
# welcome to the console
# Carol Bob
# ['Alice', 'Bob']
# ----------------------------------------------------

blogheading = "introduce to js"
print(blogheading.capitalize())
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# Introduce to js
# ----------------------------------------------------

# =====================================================

# SECTION 6: String methods (সব মেথড একসাথে)
# 📚 কী শেখা হলো: Python string এর সব গুরুত্বপূর্ণ built-in method এক section এ।
# মূল ধারণা: .center() .count() .endswith() .find() .index() .isalnum() .isalpha() .istitle() .swapcase() .title()
# 💡 কেন দরকার: Form validation, text formatting, username/email check — সব জায়গায় এই methods কাজে লাগে।

# 📚 What you learned: All important built-in string methods in Python in a single section.
# Key concepts: .center() .count() .endswith() .find() .index() .isalnum() .isalpha() .istitle() .swapcase() .title()
# 💡 Why it matters: Form validation, text formatting, username/email checks — these methods are used everywhere.
# =====================================================
str1 = "welcome to our to our console"
# count + center
print(str1.center(50))
print(a.count("Alice"))
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
#           welcome to our to our console           
# 1
# ----------------------------------------------------

# endswith
print(b.endswith("!!!"))
print(b.endswith("to", 4, 10))
# ✅ OUTPUT: True / True

# find
str1 = "he is a honest man"
print(str1.find("mannn"))  # পাওয়া না গেলে -1 return করে
# ✅ OUTPUT: -1

# index
print(str1.index("honest"))
# ✅ OUTPUT: 8

# isalnum() - শুধু সংখ্যা ও অক্ষর থাকলে True হয়
str1 = "welcometoourplace"
print(str1.isalnum())
# ✅ OUTPUT: True

# isalpha() - শুধু অক্ষর থাকতে হবে
str1 = "welcome"
print(str1.isalpha())
# ✅ OUTPUT: True

# islower() - শুধু lowercase অক্ষর থাকলে True
str1 = "hello world"
print(str1.islower())
# ✅ OUTPUT: True

# isprintable() - sob characters printable kina check kore
str1 = "we wish you a merry christmas"
print(str1.isprintable())
# ✅ OUTPUT: True

# isspace() - স্ট্রিং-এর ভেতরে শুধু space থাকলে True
str1 = " "
print(str1.isspace())
# ✅ OUTPUT: True

# istitle() - প্রতিটি word-এর প্রথম অক্ষর capital হতে হবে
str1 = "World Health Organizations"
print(str1.istitle())
# ✅ OUTPUT: True

# isupper() - সব অক্ষর capital হতে হবে
str1 = "WORLD HEALTH ORGANIZATIONS"
print(str1.isupper())
# ✅ OUTPUT: True

# swapcase - upper to lower, lower to upper
str1 = "python is an important language for me"
print(str1.swapcase())
# ✅ OUTPUT: PYTHON IS AN IMPORTANT LANGUAGE FOR ME

# title() - সব word-এর প্রথম অক্ষর capital হয়
str1 = ("he is a honest man")
print(str1.title())
# ✅ OUTPUT: He Is A Honest Man


# =====================================================

# SECTION 15: f-string formatting
# 📚 কী শেখা হলো: Python 3.6+ এর f-string — string এর ভেতরে variable সরাসরি বসানো।
# মূল ধারণা: f'হ্যালো {name}', {price:.2f} দশমিক 2 ঘর, {price:.0f} পূর্ণসংখ্যা, '{}' .format()
# 💡 কেন দরকার: ML output: f'Accuracy: {acc:.4f}' — log message, price display সবখানে f-string সবচেয়ে সহজ।

# 📚 What you learned: Python 3.6+ f-strings — inserting variables directly inside strings.
# Key concepts: f'Hello {name}', {price:.2f} 2 decimal places, {price:.0f} integer, '{}' .format()
# 💡 Why it matters: ML output: f'Accuracy: {acc:.4f}' — log messages, price display — f-strings are the easiest way.
# =====================================================
letter = "hey my name is {} and i am from {}"
country = "bangladesh"
name = "Alice"
print(letter.format(name, country))
print(f"hey my name is {name} and i am from {country}")
print("hey my name is {name} and i am from {country}")  # এখানে f নাই, তাই {} literal text হিসেবে print হবে, variable বসবে না
# ----------------------------------------------------
# ✅ OUTPUT (আউটপুট):
# hey my name is Alice and i am from bangladesh
# hey my name is Alice and i am from bangladesh
# hey my name is {name} and i am from {country}
# ----------------------------------------------------

price = 49.0009
txt = f"for only {price:.2f} dollars"  # .2f মানে: দশমিকের পরে ২টি ডিজিট (যেমন: 49.10) দেখাবে
print(txt)
# ✅ OUTPUT: for only 49.00 dollars

txt = f"for only {price:.0f}"  # .0f মানে দশমিকের পর কোনো সংখ্যা দেখাবে না, পূর্ণসংখ্যা দেখাবে
print(txt)
# ✅ OUTPUT: for only 49

txt = f"for only {price:.3f}"  # .3f মানে দশমিকের পর ৩টি ডিজিট থাকবে
print(txt)
# ✅ OUTPUT: for only 49.001

print(f"{2*30}")
# ✅ OUTPUT: 60


# =====================================================
