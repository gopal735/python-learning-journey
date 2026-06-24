"""
============================================================
  MODULES & STANDARD LIBRARY
============================================================
time, math, re, file handling, virtual environment, argparse, calendar, shutil, pyttsx3, requests.

Author  : Shusanta Kumar Paul
GitHub : python-learning-journey
============================================================
"""

# SECTION 21: Virtual Environment notes (only notes, কোড না)
# 📚 কী শেখা হলো: আলাদা project এর জন্য আলাদা Python environment isolate করা।
# মূল ধারণা: python -m venv myenv, activate.bat, deactivate, pip install, pip uninstall
# 💡 কেন দরকার: Project A তে numpy 1.20, Project B তে 1.26 — virtual env ছাড়া conflict হবে। AI/ML এ বাধ্যতামূলক।

# 📚 What you learned: Isolating separate Python environments for separate projects.
# Key concepts: python -m venv myenv, activate.bat, deactivate, pip install, pip uninstall
# 💡 Why it matters: Project A needs numpy 1.20, Project B needs 1.26 — without venv, they conflict. Mandatory in AI/ML.
# =====================================================
# virtual environment হলো এমন একটা tool যা দিয়ে একই machine এ আলাদা আলাদা
# python environment isolate করে রাখা যায়, যাতে একাধিক project এ
# আলাদা আলাদা package version use করা যায়।
#
# Creating virtual environment:
#   python -m venv myenv
#
# Activating virtual environment (Windows):
#   myenv\Scripts\activate.bat
#
# Deactivating virtual environment:
#   deactivate
#
# Installing packages:
#   pip install pandas
#
# Uninstalling packages:
#   pip uninstall pandas


# =====================================================

# SECTION 22: import variants, math module, dir()
# 📚 কী শেখা হলো: Module import করার বিভিন্ন উপায় এবং math module এর গাণিতিক functions।
# মূল ধারণা: import math, from math import sqrt,pi, from math import *, dir(math), math.nan
# 💡 কেন দরকার: AI/ML এ গণিত অপরিহার্য — numpy, scipy সব math module এর উপর ভিত্তি করে তৈরি।

# 📚 What you learned: Different ways to import modules and mathematical functions from the math module.
# Key concepts: import math, from math import sqrt,pi, from math import *, dir(math), math.nan
# 💡 Why it matters: Math is essential in AI/ML — numpy and scipy are both built on top of the math module.
# =====================================================
import math

print(math.sqrt(9))
print(math.pi)
print(math.factorial(6))
print(math.pow(2, 4))
print(math.log(10))

# importing specific names from a module
from math import sqrt, pi
print(sqrt(9))
print(pi)

# এভাবেও করা যায় (alias দিয়ে):
# from math import pi, sqrt as s
# result = s(9) * pi
# print(result)

# importing everything from a module
from math import *
print(sqrt(9))
print(pi)
print(factorial(7))
print(pow(3, 4))
print(log(10))

# dir() function - module এর ভিতরে কি কি আছে দেখায়
import math
print(dir(math))
print(math.nan, type(math.nan))


def welcome():
  print("hey you are welcome my friend")


welcome()
greeting = "he is a good student"
print(greeting)

import time
current_time = time.strftime("%H:%M:%S")
print(current_time)


# =====================================================

# SECTION 23: re module (regular expression)
# 📚 কী শেখা হলো: Text এর মধ্যে pattern খোঁজার শক্তিশালী tool।
# মূল ধারণা: import re, r'\d{3}-\d{3}-\d{4}', re.search(pattern, string), result.group()
# 💡 কেন দরকার: Email/phone validation, log file analysis, NLP text cleaning — সব জায়গায় regex অপরিহার্য।

# 📚 What you learned: A powerful tool for finding patterns inside text.
# Key concepts: import re, r'\d{3}-\d{3}-\d{4}', re.search(pattern, string), result.group()
# 💡 Why it matters: Email/phone validation, log file analysis, NLP text cleaning — regex is indispensable everywhere.
# =====================================================
import re

my_string = "123-456-7890"
pattern = r"\d{3}-\d{3}-\d{4}"
result = re.search(pattern, my_string)
if result:
  print("phone number found:", result.group())


# =====================================================

# SECTION 24: File Handling - read, write, append, with, seek/tell, truncate
# 📚 কী শেখা হলো: Python দিয়ে file এ data পড়া এবং লেখা — disk এ data persist করা।
# মূল ধারণা: open('f','r'/'w'/'a'), f.read() readline() writelines(), with open as f (auto-close), seek() tell() truncate()
# 💡 কেন দরকার: ML model save/load, dataset read, log লেখা — file handling ছাড়া কোনো real project চলে না।

# 📚 What you learned: Reading and writing files in Python — persisting data to disk.
# Key concepts: open('f','r'/'w'/'a'), f.read() readline() writelines(), with open as f (auto-close), seek() tell() truncate()
# 💡 Why it matters: Saving/loading ML models, reading datasets, writing logs — no real project runs without file handling.
# =====================================================

# read mode (file না থাকলে error হবে, তাই comment করে রাখা হলো)
# f = open("myfile.txt", 'r')
# text = f.read()
# print(text)
# f.close()

# write mode
f = open("myfile.txt", 'w')
f.write("hello world")
f.close()

# append mode
f = open("myfile.txt", 'a')
f.write("hello world")
f.close()


# Reading a file (try/except দিয়ে file not found handle করা)
try:
  f = open('my_file.txt', 'r')
  text = f.read()
  print(text)
  f.close()
except FileNotFoundError:
  print("file not found")

# Writing a file
f = open('my_file.txt', 'w')
f.write('Hello World')
f.close()

# Appending a file
f = open('my_file.txt', 'a')
f.write('Hello World Again')
f.close()

# Using with statement
# "as f" অংশে f হলো ফাইলের একটা reference, যার মাধ্যমে ফাইল অ্যাক্সেস করা যায়।
# with block শেষ হলে ফাইল automatically close হয়ে যায়।
with open('my_file.txt', 'a') as f:
  f.write("Hey, I am inside 'with' block.")

# নিচের অংশে learning.txt ফাইল read করা হবে, সেটার জন্য আগে একটা sample
# learning.txt তৈরি করে রাখা হলো (যাতে FileNotFoundError না আসে)
with open('learning.txt', 'w') as f:
  f.write("Hello\nThis is a Python learning file\nPython is fun\nBye\n")

# Reading a file with while loop
f = open('learning.txt', 'r')
while True:
  line = f.readline()
  print(line)
  if not line:
    break
f.close()

f = open('learning.txt', 'r')  # ফাইলটি খুললাম
word_to_find = 'Python'     # যেই শব্দটি খুঁজব
found = False                # শুরুতে ধরে নিলাম শব্দটি পাওয়া যায়নি

for line in f:  # ফাইলের প্রতিটি লাইন নিয়ে লুপ শুরু
  if word_to_find in line:  # যদি লাইনটিতে শব্দটি পাওয়া যায়
    print(f"শব্দ '{word_to_find}' পাওয়া গেছে: {line.strip()}")
    found = True
    break

if not found:
  print(f"শব্দ '{word_to_find}' ফাইলে পাওয়া যায়নি!")

f.close()

# উদাহরণ: ফাইলের সমস্ত লাইন পড়া এবং একে একে প্রিন্ট করা
f = open('learning.txt', 'r')
for line in f:
  print(line.strip())  # strip() দিয়ে অতিরিক্ত স্পেস ও newline সরানো হলো
f.close()

# Writing a file with while loop (writelines)
f = open('my_file.txt', 'w')
lines = ['line 1\n', 'line 2\n', 'line 3\n']
f.writelines(lines)
f.close()

# seek() and tell() function
with open('learning.txt', 'r') as f:
  print(type(f))
  # seek(6) - ফাইলের পয়েন্টারকে ৬ নম্বর position এ নিয়ে যায়
  f.seek(6)
  # tell() - পয়েন্টার এখন কোন position এ আছে তা জানায়
  print(f.tell())
  # পয়েন্টার এখন 6 position এ, তাই বাকি অংশ পড়বে
  data = (f.read())
  print(data)

# truncate() function
with open('sample.txt', 'w') as f:
  f.write("sample text")
  f.truncate(4)
with open('sample.txt', 'r') as f:
  print(f.read())


# =====================================================

# SECTION 36: argparse module (command line arguments) - notes/reference
# 📚 কী শেখা হলো: Python script কে terminal থেকে argument pass করা।
# মূল ধারণা: add_argument('url') positional, add_argument('-o','--output',default='file.jpg') optional, action='store_true' flag
# 💡 কেন দরকার: ML training: python train.py --epochs 100 --lr 0.001 --model resnet — argparse ছাড়া এই flexibility নেই।

# 📚 What you learned: Passing arguments to a Python script from the terminal.
# Key concepts: add_argument('url') positional, add_argument('-o','--output',default='file.jpg') optional, action='store_true' flag
# 💡 Why it matters: ML training: python train.py --epochs 100 --lr 0.001 --model resnet — this flexibility needs argparse.
# =====================================================
# argparse দিয়ে command line থেকে argument নেওয়া যায়। এই কোডগুলো terminal এ
# python file.py <url> <output> এভাবে চালাতে হয়, তাই এখানে শুধু reference
# হিসেবে comment করে রাখা হলো।

# import argparse
# import requests
#
# def DownloadFile(url, local_filename):
#   r = requests.get(url, stream=True)       # URL থেকে ফাইল ডাউনলোড করা হচ্ছে
#   with open(local_filename, 'wb') as f:    # লোকাল ফাইল তৈরি (wb = write binary)
#       for chunk in r.iter_content(chunk_size=512 * 1024):  # 512KB ব্লকে ডাটা পড়া
#           if chunk:
#               f.write(chunk)
#   return local_filename
#
# parser = argparse.ArgumentParser()
# parser.add_argument("url", help="URL of the image file")
# parser.add_argument("output", help="Name of the file to save the image")
# args = parser.parse_args()
# print(args.url)
# print(args.output)
# DownloadFile(args.url, args.output)

# optional argument এর example:
# parser = argparse.ArgumentParser(description="একটি ফাইল ডাউনলোড করার স্ক্রিপ্ট")
# parser.add_argument("url", help="ডাউনলোড লিংক দিন")  # positional - অবশ্যই দিতে হবে
# parser.add_argument("-o", "--output", help="সংরক্ষণের নাম", default="downloaded_file.jpg")  # optional
# args = parser.parse_args()
# print(f"URL: {args.url}")
# print(f"Output Filename: {args.output}")

# আরেকটা argparse note:
# parser = argparse.ArgumentParser(description="এই স্ক্রিপ্ট কী করবে")
# parser.add_argument("url", help="ডাউনলোড লিংক দিন")
# parser.add_argument("-o", "--output", default="output.jpg", help="ফাইলের নাম")
# parser.add_argument("-v", "--verbose", action="store_true", help="বিস্তারিত আউটপুট")
# args = parser.parse_args()
# print(args)


# =====================================================

# SECTION 37: time module (advanced) and calendar module
# 📚 কী শেখা হলো: Unix timestamp, local time struct, এবং calendar দিয়ে date সম্পর্কিত কাজ।
# মূল ধারণা: time.time() epoch, time.ctime() readable, time.localtime() struct_time, calendar.month() weekday() isleap() leapdays()
# 💡 কেন দরকার: Logging, scheduling, benchmark (কত সময় লাগলো), deadline check — সব জায়গায় time লাগে।

# 📚 What you learned: Unix timestamps, local time struct, and calendar-related operations.
# Key concepts: time.time() epoch, time.ctime() readable, time.localtime() struct_time, calendar.month() weekday() isleap() leapdays()
# 💡 Why it matters: Logging, scheduling, benchmarking (how long did it take?), deadline checks — time is needed everywhere.
# =====================================================
import time

a = time.time()   # 1970 সাল থেকে এখন পর্যন্ত মোট সেকেন্ড (epoch time / Unix timestamp)
print(a)
b = time.ctime(a)  # epoch time কে readable string এ রূপান্তর করে
print(b)
c = time.strftime(" %H:%M:%S")  # বর্তমান সময়ের ঘণ্টা, মিনিট, সেকেন্ড
print(c)

# localtime
a = time.localtime()  # লোকাল টাইম (timezone অনুযায়ী) - একটা struct_time return করে
# যেমন: time.struct_time(tm_year=2025, tm_mon=3, tm_mday=17, tm_hour=12, tm_min=45, tm_sec=30, ...)
print(a)
b = time.asctime(a)  # struct_time কে মানুষের পড়ার মতো ফরম্যাটে রূপান্তর করে
print(b)

# calendar module
import calendar

a = calendar.month(2025, 3)  # 2025 সালের মার্চ মাসের ক্যালেন্ডার
print(a)
b = calendar.calendar(2025)  # পুরো 2025 সালের ক্যালেন্ডার
print(b)
c = calendar.weekday(2025, 3, 17)  # 17 মার্চ 2025 কোন দিন (0=সোমবার)
print(c)
d = calendar.isleap(2025)  # leap year কিনা চেক করে
print(d)
e = calendar.leapdays(2000, 2025)  # 2000-2025 এর মধ্যে কতটা leap year আছে
print(e)


# =====================================================

# SECTION 41: shutil module notes (reference only)
# 📚 কী শেখা হলো: shutil দিয়ে Python থেকে file ও folder copy, move, delete, archive।
# মূল ধারণা: .copy() .copy2() .copytree() .move() .rmtree() .disk_usage() .make_archive() 'zip'
# 💡 কেন দরকার: ML এ dataset move করা, backup নেওয়া, cleanup — shutil দিয়ে Python থেকেই file management।

# 📚 What you learned: Copying, moving, deleting, and archiving files and folders using shutil.
# Key concepts: .copy() .copy2() .copytree() .move() .rmtree() .disk_usage() .make_archive() 'zip'
# 💡 Why it matters: Moving datasets, taking backups, cleanup in ML — shutil lets you manage files directly from Python.
# =====================================================
# shutil মডিউলের গুরুত্বপূর্ণ ফাংশনগুলো:
#   shutil.copy(src, dst)        -> নির্দিষ্ট ফাইল কপি করে
#   shutil.copy2(src, dst)       -> ফাইল কপি করে metadata সহ
#   shutil.copytree(src, dst)    -> সম্পূর্ণ ফোল্ডার কপি করে
#   shutil.move(src, dst)        -> ফাইল বা ফোল্ডার move করে
#   shutil.rmtree(path)          -> সম্পূর্ণ ফোল্ডার ডিলিট করে
#   shutil.disk_usage(path)      -> ড্রাইভের storage info দেয়
#   shutil.make_archive(output, format, root_dir) -> ফোল্ডার আর্কাইভ (zip/tar) করে
#
# উদাহরণ:
# import shutil
# shutil.copy("source.txt", "destination.txt")
# shutil.copy2("source.txt", "destination.txt")   # creation/modify time সহ
# shutil.copytree("source_folder", "destination_folder")
# shutil.move("source.txt", "new_folder/source.txt")
# shutil.rmtree("unwanted_folder")
# usage = shutil.disk_usage("/")
# print(f"Total: {usage.total} bytes")
# print(f"Used: {usage.used} bytes")
# print(f"Free: {usage.free} bytes")
# shutil.make_archive("backup", "zip", "my_folder")


# =====================================================

# SECTION 42: Text to Speech (pyttsx3) - Windows only, reference
# 📚 কী শেখা হলো: pyttsx3 library দিয়ে text কে voice এ রূপান্তর (Windows, internet ছাড়া)।
# মূল ধারণা: pyttsx3.init(), engine.say('text'), engine.runAndWait()
# 💡 কেন দরকার: Accessibility app, voice assistant, screen reader, AI এর text output কে human-friendly করতে।

# 📚 What you learned: Converting text to voice using the pyttsx3 library (Windows, no internet needed).
# Key concepts: pyttsx3.init(), engine.say('text'), engine.runAndWait()
# 💡 Why it matters: Accessibility apps, voice assistants, screen readers, making AI text output more human-friendly.
# =====================================================
# import pyttsx3
# engine = pyttsx3.init()
# text = "This is a sample text for regex practice."
# engine.say(text)
# engine.runAndWait()


# =====================================================

# SECTION 43: requests module notes - GET, POST, PUT, DELETE, web scraping (reference)
# 📚 কী শেখা হলো: Python থেকে internet এ request পাঠানো, API call করা, web scrape করা।
# মূল ধারণা: requests.get/post/put/delete, r.status_code (200/404/500), r.json() r.text, BeautifulSoup HTML parse
# 💡 কেন দরকার: AI model এর জন্য data collect, weather/stock/news API — সব এভাবে আসে।

# 📚 What you learned: Sending requests to the internet, calling APIs, scraping web pages from Python.
# Key concepts: requests.get/post/put/delete, r.status_code (200/404/500), r.json() r.text, BeautifulSoup HTML parse
# 💡 Why it matters: Collecting data for AI models, weather/stock/news APIs — all data comes in through requests like this.
# =====================================================
# POST request example:
# import requests
# url = "https://jsonplaceholder.typicode.com/posts"
# headers = {"Content-Type": "application/json"}  # বলে দেয় আমরা JSON পাঠাচ্ছি
# data = {"title": "my new post", "body": "this is my first post", "userId": 1}
# r = requests.post(url, json=data, headers=headers)
# print(r.status_code)
# print(r.json())

# GET request example:
# import requests
# r = requests.get('http://www.baidu.com')
# print(r.text)

# web scraping example:
# import requests
# from bs4 import BeautifulSoup
# url = "https://quotes.toscrape.com/"
# r = requests.get(url)
# soup = BeautifulSoup(r.content, "html.parser")
# print(soup.prettify())

# DELETE request example:
# url = "https://jsonplaceholder.typicode.com/posts/1"
# response = requests.delete(url)
# print(response.status_code)  # 200/204 হলে সফলভাবে মুছে গেছে

# PUT request example (data update):
# url = "https://jsonplaceholder.typicode.com/posts/1"
# update_data = {"title": "Updated Title", "body": "Updated Body", "userId": 1}
# r = requests.put(url, json=update_data)
# print(r.status_code)
# print(r.json())

# Status code এর মানে:
#   200 -> সফল
#   201 -> নতুন resource তৈরি হয়েছে (POST)
#   204 -> সফল, কিন্তু কোনো content নাই
#   400 -> Bad Request (ভুল ফরম্যাট)
#   401 -> Authorization দরকার
#   403 -> Forbidden (access নাই)
#   404 -> Not Found
#   500 -> সার্ভারের ভিতরের error


# =====================================================
