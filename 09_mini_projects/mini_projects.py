"""
============================================================
  MINI PROJECTS
============================================================
Student grade management system, Linked List, Weather tracker, Word frequency counter.

Author  : Shusanta Kumar Paul
GitHub : python-learning-journey
============================================================
"""

# SECTION 49: Mini Project - Student Grade Management System
# 📚 কী শেখা হলো: Dictionary দিয়ে CRUD system — Create, Read, Update, Delete student grade।
# মূল ধারণা: {} global dict, add_student() update_student() delete_student() view_all_students(), if name in dict
# 💡 কেন দরকার: এটাই database এর basic pattern — MySQL/MongoDB তেও INSERT UPDATE DELETE SELECT এই চারটাই।

# 📚 What you learned: A CRUD system using dictionaries — Create, Read, Update, Delete student grades.
# Key concepts: {} global dict, add_student() update_student() delete_student() view_all_students(), if name in dict
# 💡 Why it matters: This is the basic pattern behind every database — MySQL/MongoDB also uses INSERT, UPDATE, DELETE, SELECT.
# =====================================================
students_grade = {}


def add_student(name, grade):
  students_grade[name] = grade
  print(f"{name} added with grade {grade}.")


def update_student(name, grade):
  if name in students_grade:
    students_grade[name] = grade
    print(f"{name} updated with grade {grade}.")
  else:
    print(f"{name} not found.")


def delete_student(name):
  if name in students_grade:
    del students_grade[name]
    print(f"{name} deleted.")
  else:
    print(f"{name} not found.")


def view_all_students():
  if students_grade:
    for name, grade in students_grade.items():
      print(f"{name}: has grade {grade}.")
  else:
    print("No students found.")


def grade_management_demo():
  # original এ এটা input() দিয়ে menu চলতো, এখানে demo এর জন্য fixed actions দেওয়া হলো
  print("\n=== Grade Management System (demo) ===")
  add_student("Alice", "A+")
  add_student("Bob", "A")
  update_student("Bob", "A+")
  view_all_students()
  delete_student("Alice")
  view_all_students()


grade_management_demo()

# নিজে চালাতে চাইলে নিচের menu-based version uncomment করতে পারো:
# def main():
#     while True:
#         print("grade management system")
#         print("1. Add student")
#         print("2. Update student")
#         print("3. Delete student")
#         print("4. View all students")
#         print("5. Exit")
#         choice = input("Enter your choice: ")
#         if choice == '1':
#             name = input("enter student name:")
#             grade = input("enter student grade:")
#             add_student(name, grade)
#         elif choice == '2':
#             name = input("enter student name:")
#             grade = input("enter student grade:")
#             update_student(name, grade)
#         elif choice == '3':
#             name = input("enter student name:")
#             delete_student(name)
#         elif choice == '4':
#             view_all_students()
#         elif choice == '5':
#             print("Exiting the program.")
#             break
#         else:
#             print("Invalid choice. Please try again.")
# if __name__ == "__main__":
#  main()


# =====================================================

# SECTION 50: Mini Project - Linked List
# 📚 কী শেখা হলো: OOP দিয়ে Linked List implement — প্রতিটা node data + next pointer রাখে।
# মূল ধারণা: Node class (data+next=None), LinkedList class (head), insert_at_beginning/end, insert_after_node, delete_node, display
# 💡 কেন দরকার: CS এর fundamental data structure — Queue, Stack, Graph সব এই concept থেকে। Interview তে জিজ্ঞেস হয়।

# 📚 What you learned: Implementing a Linked List with OOP — each node stores data + a pointer to the next node.
# Key concepts: Node class (data+next=None), LinkedList class (head), insert_at_beginning/end, insert_after_node, delete_node, display
# 💡 Why it matters: A fundamental CS data structure — Queue, Stack, Graph all come from this concept. Asked in interviews.
# =====================================================
class Node:
  def __init__(self, data):
    self.data = data
    self.next = None


class LinkedList:
  def __init__(self):
    self.head = None

  def insert_at_beginning(self, data):
    new_node = Node(data)
    new_node.next = self.head
    self.head = new_node

  def insert_at_end(self, data):
    new_node = Node(data)
    if self.head is None:
      self.head = new_node
      return
    last = self.head
    while last.next:
      last = last.next
    last.next = new_node

  def insert_after_node(self, prev_node, data):
    if prev_node is None:
      return
    new_node = Node(data)
    new_node.next = prev_node.next
    prev_node.next = new_node

  def delete_node(self, target_data):
    if self.head is None:
      return
    if self.head.data == target_data:
      self.head = self.head.next  # head কে সরিয়ে পরের node কে head বানানো
      return

    current = self.head
    while current.next:  # শেষ node এ কিছু করতে চাইলে: while current.next:
      if current.next.data == target_data:
        current.next = current.next.next  # টার্গেট node কে মুছে তার আগের আর পরের node যুক্ত করে দেওয়া
        return
      current = current.next
    print("node with data", target_data, "not found")

  def display(self):
    current = self.head
    while current:  # সব node ভিজিট করতে চাইলে: while current:
      print(current.data, end="->")
      current = current.next
    print("None")


# original file এ এই lines class এর বাইরে আলাদাভাবে লেখা ছিল
# (self.queue, current = self.head ইত্যাদি) যেগুলো standalone চলতো না।
# সেগুলোর concept এখানেই delete_node() মেথডে integrate করে দেওয়া হয়েছে।
# নিচে সেই original explanation টা রাখা হলো reference হিসেবে:
#
# লিস্টের প্রথম node থেকে শুরু:
#   current = self.head
# যদি current.next এর data 20 হয়, তাহলে delete করো:
#   if current.next.data == 20:
#       current.next = current.next.next   # [20] কে মুছে তার পরের node এর সাথে যুক্ত করে দেয়

list1 = LinkedList()
list1.insert_at_beginning(10)
list1.insert_at_end(20)
list1.insert_at_end(30)
list1.insert_after_node(list1.head.next, 25)
list1.delete_node(20)
list1.display()


# =====================================================

# SECTION 51: Mini Project - Weather Tracker
# 📚 কী শেখা হলো: Dictionary তে date→temperature রেখে average, max, search করা।
# মূল ধারণা: list(dict.values()), dates[0:7] slicing, sum()/len() average, max(), .lower() case-insensitive
# 💡 কেন দরকার: Data analysis এর basic pattern — collect→filter→analyze। Real weather app এ API থেকে data এভাবেই process।

# 📚 What you learned: Storing date→temperature in a dictionary and computing average, max, and search.
# Key concepts: list(dict.values()), dates[0:7] slicing, sum()/len() average, max(), .lower() case-insensitive
# 💡 Why it matters: The basic data analysis pattern — collect→filter→analyze. Real weather apps process API data the same way.
# =====================================================
first_week = {
    "1 january": 12,
    "2 january": 13,
    "3 january": 14,
    "4 january": 15,
    "5 january": 16,
    "6 january": 17,
    "7 january": 18,
    "8 january": 19,
    "9 january": 20,
    "10 january": 21
}

dates = list(first_week.values())


def average_temp():
  first_week_temps = dates[0:7]
  total = sum(first_week_temps)
  count = len(first_week_temps)
  average = total / count
  return average


temperature = average_temp()
print("average temperature of first week:", temperature)


def max_temp():
  first_week_temps = dates[0:7]
  return max(first_week_temps)


max_temperature = max_temp()
print("Maximum temperature of first week:", max_temperature)


weather_info = {
    "1 january": 12,
    "2 january": 13,
    "3 january": 14,
    "4 january": 15,
    "5 january": 16,
    "6 january": 17,
    "7 january": 18,
    "8 january": 19,
    "9 january": 20,
}


def find_temp(date_input):
  date = date_input.lower()
  if date in weather_info:
    print(f"the temperature on {date} is {weather_info[date]}")
  else:
    print("date not found")
    return None


# original: date = input("enter the date:") - এখানে demo এর জন্য fixed date দেওয়া হলো
find_temp("3 january")


# =====================================================

# SECTION 52: Mini Project - Word Frequency Counter
# 📚 কী শেখা হলো: Text এর প্রতিটা word কতবার এসেছে গণনা করা।
# মূল ধারণা: poem.split() word list, len(word), dict দিয়ে count: if word not in d: d[word]=1 else d[word]+=1
# 💡 কেন দরকার: NLP এর ভিত্তি — Bag of Words, TF-IDF, search engine সব এই word frequency থেকে শুরু হয়।

# 📚 What you learned: Counting how many times each word appears in a text.
# Key concepts: poem.split() word list, len(word), dict count: if word not in d: d[word]=1 else d[word]+=1
# 💡 Why it matters: The foundation of NLP — Bag of Words, TF-IDF, and search engines all start from word frequency.
# =====================================================
poem = """
Two roads diverged in a yellow wood,
And sorry I could not travel both
And be one traveler, long I stood
And looked down one as far as I could
To where it bent in the undergrowth;
"""

multi_word = poem.split()
for word in multi_word:
  print(len(word))

correct_word = {}
# poem এর প্রতিটা word কে dictionary এর key বানিয়ে কতবার এসেছে count করা
for word in multi_word:
  if word not in correct_word:
    correct_word[word] = 1
  else:
    correct_word[word] += 1

print(correct_word)


# =====================================================
# End of file - All 52 sections completed.
# =====================================================

