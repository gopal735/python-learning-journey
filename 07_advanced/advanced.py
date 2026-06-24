"""
============================================================
  ADVANCED PYTHON
============================================================
Walrus operator, generators, lru_cache, asyncio, multithreading, multiprocessing.

Author  : Shusanta Kumar Paul
GitHub : python-learning-journey
============================================================
"""

# SECTION 40: Walrus Operator (:=)
# 📚 কী শেখা হলো: Python 3.8 এর := — একই সাথে value assign এবং সেটা expression এ ব্যবহার।
# মূল ধারণা: a:=False assign+use একসাথে, while(n:=len(list)), while(food:=list[i])!='quit'
# 💡 কেন দরকার: Same calculation দুইবার না করে compact code — while loop এ input নিয়ে সাথে সাথে check এ কার্যকর।

# 📚 What you learned: Python 3.8's := — assign a value and use it in the same expression.
# Key concepts: a:=False assign+use at once, while(n:=len(list)), while(food:=list[i])!='quit'
# 💡 Why it matters: Avoid computing the same thing twice — very useful in while loops that take input and check it immediately.
# =====================================================
# Walrus Operator python 3.8 এ আসা একটা নতুন feature, যেটা দিয়ে একই সাথে
# value assign ও সেটা ব্যবহার করা যায়।

a = True
print(a := False)

numbers = [1, 2, 3, 4]
while (n := len(numbers)):
  print(numbers.pop())  # pop() প্রতিবার একটা element কমায়, তাই len(numbers) ধাপে ধাপে কমে

happy = False
print(happy)
print(happy := True)

# input() এর জায়গায় fixed list দিয়ে demo দেখানো হলো:
foods = ["pizza", "burger", "quit"]
i = 0
result_foods = []
while (food := foods[i]) != "quit":
  result_foods.append(food)
  i += 1
print("foods (while loop demo):", result_foods)

names = ["John", "Sarah", "Alice", "Bob"]
names = [name.upper() for name in names]  # upper() দিয়ে সব letter বড় হাতের হবে
print(names)


# =====================================================

# SECTION 44: Generators
# 📚 কী শেখা হলো: একবারে একটা value তৈরি করে, সব একসাথে memory তে রাখে না।
# মূল ধারণা: yield (pause+return), next(gen) পরের value, generator object lazy, infinite_numbers() অনন্ত sequence
# 💡 কেন দরকার: ১ কোটি সংখ্যা list এ রাখা সম্ভব না — ML এ data generator দিয়ে batch-by-batch training data দেওয়া হয়।

# 📚 What you learned: Producing one value at a time — without storing everything in memory at once.
# Key concepts: yield (pause+return), next(gen) gets next value, generator is lazy, infinite_numbers() infinite sequence
# 💡 Why it matters: Can't store 10 million numbers in a list — in ML, data generators feed training data batch-by-batch.
# =====================================================
def my_generator():
  yield 1
  yield 2
  yield 3


gen = my_generator()
print(next(gen))  # Output: 1
print(next(gen))  # Output: 2
print(next(gen))  # Output: 3


def infinite_numbers():
  num = 0
  while True:
    yield num
    num += 1


gen = infinite_numbers()
print(next(gen))  # Output: 0
print(next(gen))  # Output: 1
print(next(gen))  # Output: 2
# এটা চাইলে অনন্তকাল চলতে পারে, কিন্তু next() একবারে একটাই value দেয়


def my_generators():
  for i in range(60):
    yield i


gen = my_generators()
print(next(gen))
print(next(gen))
print(next(gen))


# =====================================================

# SECTION 45: Function Caching - lru_cache
# 📚 কী শেখা হলো: একই input এ function আবার না চালিয়ে আগের result cache থেকে দেওয়া।
# মূল ধারণা: @lru_cache(maxsize=1), LRU=Least Recently Used, same input→cache hit, new input→function চলে
# 💡 কেন দরকার: Fibonacci recursion এ হাজারবার একই call ঠেকায়, API/web scraping এ বারবার একই URL fetch ঠেকায়।

# 📚 What you learned: Returning a cached result for the same input instead of running the function again.
# Key concepts: @lru_cache(maxsize=1), LRU=Least Recently Used, same input→cache hit, new input→function runs
# 💡 Why it matters: Prevents thousands of duplicate calls in Fibonacci recursion, avoids re-fetching same URLs in scraping.
# =====================================================
from functools import lru_cache
import time


@lru_cache(maxsize=1)
def some_work(n):
  time.sleep(n)
  return n


print("Now running some work")
some_work(3)
print("Done (1st call — function ran)")
some_work(3)
print("Done (2nd call — cached)")
some_work(3)
print("Done (3rd call — cached)")
some_work(3)
print("Done (4th call — cached)")
some_work(3)
print("Done (5th call — cached)")
some_work(0)  # নতুন value, আগে cache এ ছিলো না, তাই আবার চলবে
print("Done (new value — function ran again)")

# lru_cache দিয়ে web scraping caching (reference):
# from functools import lru_cache
# import requests
# @lru_cache(maxsize=10)
# def get_website_content(url):
#     print(f"Fetching data from {url}...")
#     response = requests.get(url)
#     return response.text
# print(get_website_content("https://example.com"))   # প্রথমবার সময় লাগবে
# print(get_website_content("https://example.com"))   # দ্বিতীয়বার cache থেকে আসবে

# API data caching (reference):
# from functools import lru_cache
# import time
# @lru_cache(maxsize=5)
# def fetch_data(api_url):
#     print(f"Fetching data from {api_url}...")
#     time.sleep(3)
#     return {"data": f"Response from {api_url}"}
# print(fetch_data("https://api.example.com/user/1"))  # প্রথমবার সময় লাগবে
# print(fetch_data("https://api.example.com/user/1"))  # দ্বিতীয়বার সঙ্গে সঙ্গে (cache)


# =====================================================

# SECTION 46: AsyncIO in Python
# 📚 কী শেখা হলো: একসাথে অনেক কাজ করা, একটার জন্য বসে না থেকে অন্যটা শুরু করা।
# মূল ধারণা: async def, await, asyncio.sleep(), asyncio.run(main()), sequential await vs parallel asyncio.gather()
# 💡 কেন দরকার: Web scraping, API call, database query — I/O bound কাজে asyncio দিয়ে হাজারটা request একসাথে।

# 📚 What you learned: Doing many things at once — starting the next task without waiting for the current one.
# Key concepts: async def, await, asyncio.sleep(), asyncio.run(main()), sequential await vs parallel asyncio.gather()
# 💡 Why it matters: Web scraping, API calls, DB queries — for I/O-bound tasks, asyncio handles thousands of requests at once.
# =====================================================
import asyncio


async def func1():
  # original এ এখানে requests.get দিয়ে ছবি ডাউনলোড করা হতো,
  # internet ছাড়া চালাতে সেই অংশ এর বদলে একটা ছোট sleep দেওয়া হলো
  await asyncio.sleep(1)
  print("func1")
  return "task completed successfully"


async def func2():
  await asyncio.sleep(1)
  print("func2")


async def func3():
  await asyncio.sleep(1)
  print("func3")


async def main_sequential():
  # এভাবে চালালে একটার পর একটা ক্রমান্বয়ে চলবে
  await func1()
  await func2()
  await func3()


asyncio.run(main_sequential())


async def main_parallel():
  # asyncio.gather() দিয়ে সবগুলো একসাথে চলবে
  # যেগুলোর return value নাই, সেগুলোর জায়গায় None আসবে
  L = await asyncio.gather(
      func1(),
      func2(),
      func3()
  )
  print(L)


asyncio.run(main_parallel())


# =====================================================

# SECTION 47: Multithreading in Python
# 📚 কী শেখা হলো: একই program এ একাধিক thread একসাথে চালানো — I/O bound কাজ দ্রুত করা।
# মূল ধারণা: threading.Thread(target=func,args=[n]), t.start() t.join(), time.perf_counter(), ThreadPoolExecutor executor.map()
# 💡 কেন দরকার: 3টা download sequential=9s, thread দিয়ে parallel=3s — Python GIL এর কারণে CPU bound এ threading কম কার্যকর।

# 📚 What you learned: Running multiple threads at the same time in one program — speeding up I/O-bound tasks.
# Key concepts: threading.Thread(target=func,args=[n]), t.start() t.join(), time.perf_counter(), ThreadPoolExecutor executor.map()
# 💡 Why it matters: 3 downloads sequential=9s, with threads parallel=3s — Python GIL limits threading for CPU-bound tasks.
# =====================================================
import threading
from concurrent.futures import ThreadPoolExecutor


def func(seconds):
  print(f"Sleeping {seconds} second(s)")
  time.sleep(seconds)
  return seconds


# normal (sequential) code - এক এক করে চলবে:
# func(4)
# func(2)
# func(1)

# একই কাজ thread দিয়ে - একসাথে চলবে:
def threading_demo():
  time1 = time.perf_counter()
  t1 = threading.Thread(target=func, args=[1])  # সময় কমানোর জন্য 4,2,3 এর বদলে ছোট value
  t2 = threading.Thread(target=func, args=[1])
  t3 = threading.Thread(target=func, args=[1])
  t1.start()
  t2.start()
  t3.start()
  # join() মানে: একটার কাজ শেষ হওয়া পর্যন্ত wait করে তারপর পরেরটা শুরু হয় না -
  # বরং main thread কে wait করায় যাতে সব thread শেষ হওয়ার আগে program বন্ধ না হয়
  t1.join()
  t2.join()
  t3.join()
  time2 = time.perf_counter()
  # পারফরম্যান্স টেস্টের জন্য সময় মাপা হলো
  print(time2 - time1)


threading_demo()


# ThreadPoolExecutor দিয়ে demo
def poolingDemo():
  with ThreadPoolExecutor() as executor:
    l = [1, 1, 1]  # সময় কমানোর জন্য ছোট value
    results = executor.map(func, l)
    for result in results:
      print(result)


poolingDemo()


# =====================================================

# SECTION 48: Multiprocessing & concurrent.futures (reference - network দরকার)
# 📚 কী শেখা হলো: একাধিক CPU core ব্যবহার করে CPU bound কাজ সত্যিকারভাবে parallel করা।
# মূল ধারণা: multiprocessing.Process(target,args), p.start() p.join(), ProcessPoolExecutor, if __name__=='__main__' বাধ্যতামূলক
# 💡 কেন দরকার: Threading GIL এ আটকে, কিন্তু multiprocessing আলাদা process — image processing, model training এ কাজে লাগে।

# 📚 What you learned: Using multiple CPU cores to truly parallelize CPU-bound work.
# Key concepts: multiprocessing.Process(target,args), p.start() p.join(), ProcessPoolExecutor, if __name__=='__main__' mandatory
# 💡 Why it matters: Threading is blocked by GIL, but multiprocessing uses separate processes — great for image processing and model training.
# =====================================================
# Multiprocessing দিয়ে একসাথে একাধিক image download করা (internet দরকার, তাই comment):
#
# import multiprocessing
# import requests
#
# def downloadingImage(url, name):
#     print(f"Start downloading {name} from {url}")
#     r = requests.get(url)
#     open(f"image_{name}.jpg", "wb").write(r.content)
#     print(f"Finished downloading {name}")
#
# if __name__ == "__main__":
#     url = "https://picsum.photos/2000/3000"
#     pros = []
#     for i in range(5):
#         p = multiprocessing.Process(target=downloadingImage, args=(url, i))
#         p.start()
#         pros.append(p)
#     for p in pros:
#         p.join()

# concurrent.futures.ProcessPoolExecutor দিয়ে একই কাজ (reference):
#
# import concurrent.futures
# import requests
#
# def downloadingImage(url, name):
#     print(f"Start downloading {name} from {url}")
#     r = requests.get(url)
#     open(f"image_{name}.jpg", "wb").write(r.content)
#     print(f"Finished downloading {name}")
#
# if __name__ == "__main__":
#     url = "https://picsum.photos/2000/3000"
#     with concurrent.futures.ProcessPoolExecutor() as executor:
#       l1 = [url for i in range(5)]
#       l2 = list(range(5))
#       results = executor.map(downloadingImage, l1, l2)
#       # map() একসাথে (parallel) অনেকগুলো প্রসেস চালায়, তাই কাজ দ্রুত শেষ হয়
#       for r in results:
#        print(r)


# =====================================================
