"""
============================================================
  DATA STRUCTURES
============================================================
List (methods, comprehension, slicing), Tuple (immutability), Set (set operations), Dictionary (CRUD methods).

Author  : Shusanta Kumar Paul
GitHub : python-learning-journey
============================================================
"""

# SECTION 11: List - indexing, membership, comprehension, methods
# 📚 কী শেখা হলো: Python এর সবচেয়ে বেশি ব্যবহৃত data structure, সব operation একসাথে।
# মূল ধারণা: marks[0], marks[-3], in operator, [i*i for i in range(10)], .append() .sort() .reverse() .copy() .extend()
# 💡 কেন দরকার: Dataset, result, training data — ML এ সব কিছু list এ রাখা হয়।

# 📚 What you learned: Python's most-used data structure — all operations in one section.
# Key concepts: marks[0], marks[-3], in operator, [i*i for i in range(10)], .append() .sort() .reverse() .copy() .extend()
# 💡 Why it matters: Datasets, results, training data — everything in ML is stored in lists.
# =====================================================
marks = [3, 4, 5, "Justin"]
print(marks)
print(type(marks))
print(marks[0])
print(marks[1])
print(marks[2])
print(marks[3])
print(marks[-3])
print(marks[len(marks) - 3])
print(marks[5 - 3])

if 7 in marks:
  print("yes")
else:
  print("no")

if "Justin" in marks:
  print("yes")
else:
  print("no")

if "us" in "Justin":
  print("yes")
else:
  print("no")

print(marks)
print(marks[1:-1])
print(marks[1:4:5])

# list comprehension
lst = [i * i for i in range(10)]
print(lst)
lst = [i * i for i in range(10) if i % 2 == 0]
print(lst)

# list methods
l = [11, 45, 1, 2, 4, 6, 1, 1]
print(l)

# append
l.append(7)
print(l)

# sort
l.sort(reverse=True)
print(l)

# reverse
l.reverse()
print(l)

# index
print(l.index(1))

# count
print(l.count(1))

# copy
m = l.copy()
m[0] = 0
print(l)

# insert
l.insert(1, 899)
print(l)

m = [900, 1000, 1200]
k = l + m
print(k)

l.extend(m)
print(l)


# =====================================================

# SECTION 13: List with mixed types, slicing, tuple basics
# 📚 কী শেখা হলো: List এ int/str/bool একসাথে, slicing এর step parameter।
# মূল ধারণা: [3,4,'Justin',True], marks[1:4:2], negative indexing
# 💡 কেন দরকার: Real data সব সময় same type না — student info: ['Justin', 18, True, 95.5] এভাবেই রাখা হয়।

# 📚 What you learned: Storing int/str/bool together in a list, step in slicing.
# Key concepts: [3,4,'Justin',True], marks[1:4:2], negative indexing
# 💡 Why it matters: Real data is never the same type — student info: ['Justin', 18, True, 95.5] is stored this way.
# =====================================================
marks = [3, 4, 5, "Justin", True]
print(marks)
print(type(marks))
print(marks[3])   # str element
print(marks[4])   # bool element
print(marks[-1])  # negative index

print(marks[1:-1])
print(marks[1:4])
print(marks[1:4:2])  # step slicing

lst = [i for i in range(5)]
print(lst)


# =====================================================

# SECTION 14: Tuple - indexing, methods
# 📚 কী শেখা হলো: Tuple হলো list এর মতো কিন্তু immutable — পরিবর্তন করতে list এ convert করতে হয়।
# মূল ধারণা: (1,2,'green',True), tuple→list→edit→tuple, .count(), .index(6,4,11)
# 💡 কেন দরকার: পরিবর্তনযোগ্য নয় এমন data (coordinates, দিন-মাস, রঙ কোড) tuple এ রাখা হয়।

# 📚 What you learned: Tuple is like a list but immutable — must convert to list to edit.
# Key concepts: (1,2,'green',True), tuple→list→edit→tuple, .count(), .index(6,4,11)
# 💡 Why it matters: Data that shouldn't change (coordinates, month/day, color codes) is kept in tuples.
# =====================================================
tup = (1, 2, 76, 342, 32, "green", True)
print(type(tup), (tup))
print(tup[0])
print(tup[1])
print(tup[2])
print(tup[3])
print(tup[4])
print(tup[5])
print(tup[6])
print(len(tup))
print(tup[-1])
print(tup[len(tup) - 1])
print(tup[6 - 3])
print(tup[3])

if 342 in tup:
  print("yes 342 is present in the tuple")
else:
  print("no")

tup2 = tup[1:4]
print(tup2)

# tuple method - tuple immutable, so convert to list, edit, then back to tuple
countries = ("spain", "bangladesh", "india", "indonesia")
temp = list(countries)
temp.append("russia")
temp.pop(3)
temp[2] = "finland"
countries = tuple(temp)
print(countries)

# count
tuple1 = (
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17,
)
count_3 = tuple1.count(3)
print("count of 3 in tuple is:", count_3)

# index
tuple1 = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
index_6 = tuple1.index(6, 4, 11)
print("index of 6 in tuple is:", index_6)


# =====================================================

# SECTION 17: Sets and set methods
# 📚 কী শেখা হলো: Set — unordered unique collection, গণিতের set theory এর মতো operation।
# মূল ধারণা: {2,3,4}, set(), .union() .intersection() .difference() .symmetric_difference() .isdisjoint() .issuperset()
# 💡 কেন দরকার: Duplicate বাদ দেওয়া, common item খোঁজা — ML এ unique label, vocabulary বের করতে set ব্যবহার।

# 📚 What you learned: Set — unordered unique collection, with operations like math set theory.
# Key concepts: {2,3,4}, set(), .union() .intersection() .difference() .symmetric_difference() .isdisjoint() .issuperset()
# 💡 Why it matters: Removing duplicates, finding common items — in ML, sets are used to extract unique labels and vocabulary.
# =====================================================
s = {2, 3, 4, 5}
print(s)
info = {"carla", 19, False, 5, 8, 19}
print(info)
empty_set = set()
print(type(empty_set))
for value in info:
  print(value)

# set methods
s1 = {1, 2, 3, 4}
s2 = {3, 4, 5, 6}

# union - দুটি সেটের সব unique উপাদান একত্র করে নতুন set বানায়
print(s1.union(s2))

# intersection - দুই সেটে যেসব common উপাদান আছে সেগুলো বের করে
print(s1.intersection(s2))

# difference - s1 তে আছে কিন্তু s2 তে নাই এমন উপাদান বের করে
print(s1.difference(s2))

# symmetric_difference - যেসব উপাদান শুধু একটা সেটে আছে (দুটোতে নাই)
print(s1.symmetric_difference(s2))

# isdisjoint - কোনো common উপাদান না থাকলে True
print(s1.isdisjoint(s2))

# issuperset - s1 এ s2 এর সব উপাদান থাকলে True
print(s1.issuperset(s2))

# নিচের মেথডগুলো set টাকে সরাসরি পরিবর্তন করে দেয় (in-place), তাই প্রতিবার আগের মান দিয়ে রিসেট করা হলো

# update - s1 এর মধ্যে s2 এর সব উপাদান add করে দেয়
s1.update(s2)
print(s1)

s1 = {1, 2, 3, 4}
# intersection_update - s1 কে update করে শুধু common উপাদান রেখে
s1.intersection_update(s2)
print(s1, s2)

s1 = {1, 2, 3, 4}
# symmetric_difference_update - s1 কে update করে symmetric difference দিয়ে
s1.symmetric_difference_update(s2)
print(s1)

s1 = {1, 2, 3, 4}
# difference_update - s1 থেকে s2 তে থাকা common উপাদান বাদ দিয়ে দেয়
s1.difference_update(s2)
print(s1)


# =====================================================

# SECTION 18: Dictionary and dict methods
# 📚 কী শেখা হলো: Dictionary — key-value pair এ data রাখার সবচেয়ে কার্যকর উপায়।
# মূল ধারণা: {'key':val}, .keys() .values() .items(), for k,v in dic.items(), .update() .clear() .pop() .popitem() del
# 💡 কেন দরকার: API response, JSON data, config — সব dict। ML এ hyperparameter: {'lr':0.01,'epochs':100} এভাবেই।

# 📚 What you learned: Dictionary — the most effective way to store data as key-value pairs.
# Key concepts: {'key':val}, .keys() .values() .items(), for k,v in dic.items(), .update() .clear() .pop() .popitem() del
# 💡 Why it matters: API responses, JSON data, configs — all come as dicts. ML hyperparameters: {'lr':0.01,'epochs':100}.
# =====================================================
dic = {"alice": "human being", "spoon": "object"}
print(dic["alice"])
print(dic["spoon"])
print(dic.keys())
print(dic.values())
for key in dic.keys():
  print(f"the value corresponding to the key {key} is {dic[key]}")

print(dic.items())
for key, value in dic.items():
  print(f"the value corresponding to the key {key} in dic is {value}")

dic = {
    12: "Alice",
    34: "Bob",
    46: "Carol",
}
print(dic[46])
print(dic[34])

ep1 = {122: 45, 123: 89, 567: 69, 670: 69}
ep2 = {222: 67, 566: 90}
ep1.update(ep2)
print(ep1)
ep1.clear()
print(ep1)

# del method
del ep2[566]
print(ep1)

# pop method
ep1 = {122: 45, 123: 89, 567: 69, 670: 69}
ep2 = {222: 67, 566: 90}
ep1.update(ep2)
ep1.pop(122)    # ep1 dictionary থেকে 122 key এর value মুছে ফেলে
print(ep1)
ep1.popitem()   # dictionary এর শেষ item মুছে ফেলে এবং সেটি return করে
print(ep1)


# =====================================================
