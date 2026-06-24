"""
============================================================
  OBJECT-ORIENTED PROGRAMMING (OOP)
============================================================
Classes, objects, constructors, inheritance (5 types), access modifiers, static/class methods, decorators, property, dunder methods, operator overloading.

Author  : Shusanta Kumar Paul
GitHub : python-learning-journey
============================================================
"""

# SECTION 28: Classes and Objects
# 📚 কী শেখা হলো: OOP এর মূল ধারণা — real-world জিনিসকে code এ model করা।
# মূল ধারণা: class, object (instance), attribute, method, self, __init__(self,n,o) constructor
# 💡 কেন দরকার: AI/ML এ Model, Layer, Dataset সব class — PyTorch: class MyModel(nn.Module): def __init__: super().__init__()

# 📚 What you learned: The core concept of OOP — modeling real-world things in code.
# Key concepts: class, object (instance), attribute, method, self, __init__(self,n,o) constructor
# 💡 Why it matters: In AI/ML, Model, Layer, Dataset are all classes — PyTorch: class MyModel(nn.Module): def __init__: super().__init__()
# =====================================================
class Person:
  name = "Alice"
  occupation = "machine learning engineer"
  networth = 10

  def info(self):
    # self মানে যেই object দিয়ে method কে call করা হচ্ছে সেই object টাকে বোঝায়
    print(f"{self.name} is a {self.occupation}")


a = Person()
b = Person()
c = Person()
a.name = "Alice"
a.occupation = "accountant"
b.name = "Bob"
b.occupation = "HR"
c.name = "Carol"
c.occupation = "software engineer"
a.info()
b.info()
c.info()


# constructor
class Person:
  def __init__(self, n, o):  # 'n' = নাম, 'o' = পেশা
    # print("object created")
    self.name = n   # 'self.name' নামের attribute তৈরি হচ্ছে, যেটা 'n' এর মান ধারণ করবে
    self.occu = o   # 'self.occu' পেশার attribute, 'o' এর মান ধারণ করবে

  def info(self):
    print(f"{self.name} is a {self.occu}")  # info মেথডে নাম ও পেশা print করা হবে


# দুটি object তৈরি করা হচ্ছে:
p = Person("Alice", "engineer")
# c = Person(1,2,3)  # এটা error দিবে কারণ constructor এ মাত্র 2টা parameter (n, o) আছে, self automatic পাস হয়
b = Person("Bob", "data scientist")

p.info()  # 'Alice is a engineer' প্রিন্ট করবে
b.info()  # 'Bob is a data scientist' প্রিন্ট করবে

# ব্যাখ্যা:
# class Person: - Person নামের একটি class তৈরি করা হয়েছে, মানুষের তথ্য রাখার জন্য
# __init__(self, n, o): - constructor, নতুন object তৈরি হওয়ার সাথে সাথেই এটা চলে
# self.name = n, self.occu = o - n ও o কে attribute এ store করা হচ্ছে
# def info(self): - object এর নাম ও পেশা প্রদর্শন করে


# =====================================================

# SECTION 29: Decorators
# 📚 কী শেখা হলো: Function কে wrap করে তার আগে/পরে অতিরিক্ত কাজ করানোর elegant পদ্ধতি।
# মূল ধারণা: def greet(func), inner def mfx(*args,**kwargs), return mfx, @greet syntax
# 💡 কেন দরকার: Logging, authentication, timing, caching — ML এ @torch.no_grad(), Flask এ @app.route() সব decorator।

# 📚 What you learned: An elegant way to wrap a function and do extra work before/after it.
# Key concepts: def greet(func), inner def mfx(*args,**kwargs), return mfx, @greet syntax
# 💡 Why it matters: Logging, authentication, timing, caching — in ML: @torch.no_grad(), in Flask: @app.route() are all decorators.
# =====================================================
def greet(func):
  # greet একটা ফাংশন, যেটা আরেকটা ফাংশনকে argument হিসেবে নেয়
  # এবং একটা নতুন ফাংশন mfx রিটার্ন করে, যা মূল ফাংশনের আগে ও পরে কিছু কাজ করে
  def mfx(*args, **kwargs):
    # *args দিয়ে অসংখ্য positional argument নেওয়া যায় (tuple হিসেবে)
    # **kwargs দিয়ে keyword argument গুলো dictionary হিসেবে পাওয়া যায়
    print("good morning")
    func(*args, **kwargs)
    print("thanks for using the functions")
  return mfx


@greet
def hello():
  print("hello world")


@greet
def add(a, b):
  print(a + b)


hello()
add(1, 2)

# আরেকটা decorator example (reference হিসেবে):
# def greet(func):
#   def inner():
#       print("he is passionate about his work")
#       func()
#   return inner
# @greet
# def name():
#   print("Alice is a good student")
# @greet
# def age():
#   print("Alice is 22 years old")
# name()
# age()


# =====================================================

# SECTION 30: Getter and Setter (@property)
# 📚 কী শেখা হলো: @property decorator দিয়ে class এর attribute কে controlled way তে access ও modify করা।
# মূল ধারণা: @property (getter), @name.setter (setter), _value (private convention), validation করা যায়
# 💡 কেন দরকার: temperature < -273 হলে error, age < 0 reject — getter-setter ছাড়া invalid value ঠেকানো কঠিন।

# 📚 What you learned: Controlled access and modification of class attributes using @property decorator.
# Key concepts: @property (getter), @name.setter (setter), _value (private convention), enables validation
# 💡 Why it matters: Reject temperature < -273, reject age < 0 — without getter-setter, blocking invalid values is hard.
# =====================================================
class MyClass:
  def __init__(self, value):
    self._value = value

  def show(self):
    print(f"value is {self._value}")

  @property
  def ten_value(self):
    return 10 * self._value

  @ten_value.setter
  def ten_value(self, new_value):
    self._value = new_value / 10


obj = MyClass(10)
obj.ten_value = 67
print(obj.ten_value)
obj.show()

# Property এর আরো কিছু example (reference হিসেবে রাখা হলো):
# class cel:
#     def __init__(self, temp):
#         self.temp = temp
#     def cale(self):
#         print("Celsius to Fahrenheit:", (self.temp*9/5)+32)
#     @property
#     def temp(self):
#         return self._temp
#     @temp.setter
#     def temp(self, value):
#         if value < 0:
#             raise ValueError("Temperature below absolute zero is not possible")
#         self._temp = value
# c = cel(20)
# c.cale()
# print(c.temp)
# c.temp = 10

# class person:
#     def __init__(self, age):
#         self._age = age
#     @property
#     def age(self):
#         return self._age
#     @age.setter
#     def age(self, new_age):
#         if new_age < 0:
#             print("Age can't be negative")
#         else:
#             self.new_age = new_age
# p1 = person(20)
# print(p1.age)

# আরো একটা বড় property example - User class (reference, পুরো লেখা হলো না, কারণ password
# attribute এর getter/setter এর জন্য name mangling লাগে, এটা শুধু idea দেখানোর জন্য):
# class User:
#   def __init__(self, name, age, address, phone, email, password):
#       self.name = name
#       ...
#   @property
#   def name(self):
#       return self.__name
#   @name.setter
#   def name(self, name):
#       self.__name = name
#   ... (এভাবে age, address, phone, email, password এর জন্যও getter/setter বানানো যায়)


# =====================================================

# SECTION 31: Inheritance - Single Inheritance
# 📚 কী শেখা হলো: একটা class এর property ও method অন্য class এ নতুন করে না লিখে পাওয়া।
# মূল ধারণা: class Programmer(Employee), parent এর সব method child এ পাওয়া, child এ নতুন method
# 💡 কেন দরকার: Code reuse — ML এ class ResNet(BaseModel): শুধু নিজের বিশেষত্ব যোগ করে, বাকিটা inherit।

# 📚 What you learned: Getting a parent class's properties and methods in a child class without rewriting.
# Key concepts: class Programmer(Employee), child gets all parent methods, child can add new methods
# 💡 Why it matters: Code reuse — in ML: class ResNet(BaseModel): only adds its own speciality, inherits the rest.
# =====================================================
# inheritance এর মাধ্যমে একটা class এর attribute ও method অন্য class এ
# পুনরায় ব্যবহার করা যায়। এক class থেকে অন্য class এ বৈশিষ্ট্য নেওয়ার
# প্রক্রিয়াকেই inheritance বলে।

class Employee:
  def __init__(self, name, salary):
    self.name = name
    self.salary = salary

  def showdetails(self):
    print(f"the name of employee is {self.name} and salary is {self.salary}")


class Programmer(Employee):
  def showLanguage(self):
    print("the language of programmer is python")


e1 = Employee("Alice Johnson", 100000)
e1.showdetails()
e2 = programmer("Bob Smith", 2550)
e2.showdetails()
e2.showLanguage()


# =====================================================

# SECTION 32: Access Modifiers (public, protected, private)
# 📚 কী শেখা হলো: Class এর attribute/method কতটুকু publicly accessible সেটা নিয়ন্ত্রণ করা।
# মূল ধারণা: self.name (public), self._age (protected, convention), self.__secret (private, name mangling)
# 💡 কেন দরকার: Password, salary, internal state — private রাখলে accidentally পরিবর্তন হয় না।

# 📚 What you learned: Controlling how accessible a class's attributes and methods are.
# Key concepts: self.name (public), self._age (protected, convention), self.__secret (private, name mangling)
# 💡 Why it matters: Password, salary, internal state — keeping them private prevents accidental modification.
# =====================================================
class ClubMember:
  def __init__(self, name, age, secret):
    self.name = name          # Public variable
    self._age = age           # Protected variable
    self.__secret = secret    # Private variable

  def display(self):
    print(f"Name: {self.name}, Age: {self._age}, Secret: {self.__secret}")


member = ClubMember("Ali", 30, "Special Record")
member.display()

print(member.name)   # Public - বাইরে থেকে access করা যায়
print(member._age)   # Protected - access করা যায়, কিন্তু এড়িয়ে চলা ভালো
# print(member.__secret)  # Private - এটা করলে AttributeError আসবে


# =====================================================

# SECTION 33: Static variable, static method, class method
# 📚 কী শেখা হলো: তিন ধরনের variable/method — instance, class (static), classmethod।
# মূল ধারণা: class var (সব object শেয়ার), @staticmethod (self নেই), @classmethod (cls নেয়, class state পরিবর্তন), alternative constructor
# 💡 কেন দরকার: Employee count → class variable, company-wide rule → classmethod, utility → staticmethod।

# 📚 What you learned: Three types of variables/methods — instance, class (static), and classmethod.
# Key concepts: class var (shared by all objects), @staticmethod (no self), @classmethod (takes cls, modifies class state), alternative constructor
# 💡 Why it matters: Employee count → class variable, company-wide rule → classmethod, utility → staticmethod.
# =====================================================
class Employee:
  total_employees = 0  # Static variable

  def __init__(self, name, salary):
    self.name = name
    self.salary = salary
    Employee.total_employees += 1  # প্রতি নতুন Employee তৈরি হলে এই count বাড়বে

  @staticmethod
  def show_company_info():
    print("Welcome to the XYZ Company!")


Employee.show_company_info()

emp1 = Employee("John", 5000)
emp2 = Employee("Alice", 6000)

print(f"Employee 1: {emp1.name}, Salary: {emp1.salary}")
print(f"Employee 2: {emp2.name}, Salary: {emp2.salary}")
print("Total employees:", Employee.total_employees)


# instance variable vs class variable
class Employee:
  companyname = "apple"
  noofemployee = 0

  def __init__(self, name):
    self.name = name
    self.raise_amount = 0.02
    Employee.noofemployee += 1

  def showdetails(self):
    print(f"the name of the employee is {self.name} and the raise amount in {self.noofemployee} sized {self.companyname} is {self.raise_amount}")


emp1 = Employee("Alice")  # emp1 instance
emp1.raise_amount = 0.3
emp1.companyname = "apple india"
emp1.showdetails()
emp2 = Employee("Bob")  # emp2 instance
emp2.showdetails()


# class method - class এর কিছু পরিবর্তন করতে দেয় (যেমন company নাম change)
class Employee:
  company = "apple"

  def show(self):
    print(f"the name is {self.name} and company is {self.company}")

  @classmethod  # classmethod দিয়ে class এর কিছু attribute change করা যায়
  def changecompany(cls, newcompany):
    cls.company = newcompany


e1 = Employee()
e1.name = "Alice"
e1.show()
e1.changecompany("tesla")
e1.show()
print(Employee.company)


# class method as alternative constructor
class Employee:
  def __init__(self, name, salary):
    self.name = name
    self.salary = salary

  @classmethod
  def fromstr(cls, string):
    return cls(string.split("-")[0], string.split("-")[1])


e1 = Employee("Alice", 12000)
print(e1.name)
print(e1.salary)
string = "Bob-14000"
e2 = employee.fromstr(string)
print(e2.name)
print(e2.salary)

# dir, __dict__ এবং help() (reference হিসেবে):
# x = [1, 2, 3]
# print(dir(x))
# print(x.__add__)
# class employee:
#   def __init__(self, name):
#     self.name = name
#   def show(self):
#     print(f"the name is {self.name}")
# e1 = Employee("Alice")
# print(e1.__dict__)
# print(help(employee))


# =====================================================

# SECTION 34: super keyword
# 📚 কী শেখা হলো: Child class এর ভেতর থেকে parent class এর method বা constructor call করা।
# মূল ধারণা: super().__init__(name,id), child এর extra param আলাদা, parent বদলালেও child ঠিক থাকে
# 💡 কেন দরকার: PyTorch এ: super().__init__() সব neural network class এ থাকে — ছাড়া parent এর setup miss হয়।

# 📚 What you learned: Calling the parent class's method or constructor from inside a child class.
# Key concepts: super().__init__(name,id), child sets extra params separately, child stays correct even if parent changes
# 💡 Why it matters: In PyTorch: super().__init__() is in every neural network class — without it, parent setup is missed.
# =====================================================
class Employee:
  def __init__(self, name, id):
    self.name = name
    self.id = id


class Programmer(Employee):
  def __init__(self, name, id, lang):
    # super() দিয়ে parent class এর __init__ এর কোড reuse করা যায়
    # (self, name, id - এগুলো parent থেকেই নেওয়া, lang নতুন)
    super().__init__(name, id)
    self.lang = lang


e1 = Employee("Alice", 420)
e2 = programmer("Bob", 2345, "python")
print(e2.name)
print(e2.id)
print(e2.lang)


# =====================================================

# SECTION 35: 5 Types of Inheritance
# 📚 কী শেখা হলো: Python এ inheritance এর পাঁচটা ধরন — hierarchy কীভাবে সাজানো যায়।
# মূল ধারণা: Single (A→B), Multiple (A,B→C), Multilevel (A→B→C chain), Hierarchical (A→B এবং A→C), Hybrid (mix) + MRO
# 💡 কেন দরকার: Complex system design, ML framework model hierarchy — এই patterns সবখানে।

# 📚 What you learned: Five types of inheritance in Python — different ways to arrange class hierarchies.
# Key concepts: Single (A→B), Multiple (A,B→C), Multilevel (A→B→C chain), Hierarchical (A→B and A→C), Hybrid (mix) + MRO
# 💡 Why it matters: Complex system design, ML framework model hierarchies — these patterns appear everywhere.
# =====================================================

# ---- 1) Single Inheritance ----
class Parent:
  def __init__(self, name, mobile):
    self.name = name
    self.mobile = mobile

  def show(self):
    print("name:", self.name)
    print("mobile:", self.mobile)


class Child(Parent):
  def __init__(self, name, mobile, age):
    # Parent.__init__(self, name, mobile) - এভাবেও super() use করা যায়।
    # super() ব্যবহার করলে ভবিষ্যতে parent class পরিবর্তন হলেও কোড ঠিক থাকবে।
    Parent.__init__(self, name, mobile)
    self.age = age

  def str(self):
    return f"{self.name} cannot use mobile {self.mobile} until they are {self.age} years old"


d1 = Parent("Alice", "+1-555-0100")
d1.show()

d2 = Child("Alice", "+1-555-0100", 10)
print(d2.str())


# ---- 2) Multiple Inheritance ----
class Employee:
  def __init__(self, name):
    self.name = name

  def show(self):
    print(f"Name: {self.name}")


class Dancer:
  def __init__(self, dance):
    self.dance = dance

  def show(self):
    print(f"Dance: {self.dance}")


class EmployeeDancer(Employee, Dancer):
  def __init__(self, name, dance):
    self.name = name
    self.dance = dance


e1 = EmployeeDancer("Alice", "ballet")
e1.show()


# ---- 3) Multilevel Inheritance ----
class Animal:
  def __init__(self, name, color):
    self.name = name
    self.color = color

  def show(self):
    print(f"Name: {self.name}")


class Dog(Animal):
  def __init__(self, name, color, breed):
    super().__init__(name, color)
    self.breed = breed

  def show(self):
    print(f"breed: {self.breed}")


class GoldenRetriever(Dog):
  def __init__(self, name, color, breed):
    super().__init__(name, color, breed)


e1 = GoldenRetriever("Tommy", "brown", "retriever")
print(f"Name: {e1.name}")
print(f"Color: {e1.color}")
print(f"Breed: {e1.breed}")


# ---- 4) Hierarchical Inheritance ----
class Animal:
  def __init__(self, name, color):
    self.name = name
    self.color = color

  def show(self):
    print(f"Name: {self.name}")
    print(f"Color: {self.color}")


class Dog(Animal):
  def __init__(self, name, color):
    super().__init__(name, color)


class Cat(Animal):
  def __init__(self, name, color):
    super().__init__(name, color)


class GoldenRetriever(Dog):
  def __init__(self, name, color):
    super().__init__(name, color)


class SiameseCat(Cat):
  def __init__(self, name, color):
    super().__init__(name, color)


e1 = GoldenRetriever("Tommy", "brown")
e2 = SiameseCat("Kitty", "white")
e1.show()
e2.show()


# ---- 5) Hybrid Inheritance ----
class Human:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def show(self):
    print(f"name: {self.name}")
    print(f"age: {self.age}")


class Student(Human):
  def __init__(self, name, age, subject):
    super().__init__(name, age)
    self.subject = subject

  def show(self):
    super().show()
    print(f"subject: {self.subject}")


class Teacher(Human):
  def __init__(self, name, age, subject):
    super().__init__(name, age)
    self.subject = subject

  def show(self):
    super().show()
    print(f"subject: {self.subject}")


class Teacher1(Teacher):
  def __init__(self, name, age, subject):
    super().__init__(name, age, subject)


e1 = Student("Alice", 18, "computer science")
e1.show()
e2 = Teacher("Dr. Smith", 35, "english")
e2.show()
e3 = Teacher1("Dr. Lee", 40, "chemistry")
e3.show()


# =====================================================

# SECTION 38: Dunder (magic) methods - __len__, __str__, __repr__, __call__
# 📚 কী শেখা হলো: Python এর magic method — built-in behavior কে custom class এ customize করা।
# মূল ধারণা: __len__→len(obj), __str__→print(obj), __repr__→repr()/debug, __call__→obj() function এর মতো
# 💡 কেন দরকার: ML এ model(x) call করলে __call__ চলে → forward() trigger হয় (PyTorch এর core pattern)।

# 📚 What you learned: Python's magic methods — customizing built-in behavior in custom classes.
# Key concepts: __len__→len(obj), __str__→print(obj), __repr__→repr()/debug, __call__→obj() callable like a function
# 💡 Why it matters: In ML, calling model(x) triggers __call__ → which fires forward() — this is PyTorch's core pattern.
# =====================================================

# __len__
class Employee:
  def __init__(self, name):
    self.name = name

  def __len__(self):
    i = 0
    for ch in self.name:
      i = i + 1
    return i


e1 = Employee("Alice")
print(e1.name)
print(len(e1))


# __str__
class Employee:
  def __init__(self, name):
    self.name = name

  def __str__(self):
    return f"the name of the employee is {self.name}"


e1 = Employee("Alice")
print(e1)


# __repr__
class Employee:
  def __init__(self, name):
    self.name = name

  def __repr__(self):
    # __repr__ মেথড object print করার সময় কী আউটপুট দেখাবে সেটা customize করে
    return f"Employee(name='{self.name}')"


e1 = Employee("Alice")
print(e1)


# __call__
class Employee:
  def __init__(self, name):
    self.name = name

  def __call__(self):
    print(f"{self.name} is callable!")


e1 = Employee("Alice")
e1()


# =====================================================

# SECTION 39: Operator Overloading (সব dunder operator method)
# 📚 কী শেখা হলো: Custom class এ +, -, *, /, //, %, **, >>, <<, +=  operator define করা।
# মূল ধারণা: __add__ __sub__ __mul__ __truediv__ __floordiv__ __mod__ __pow__ __rshift__ __lshift__ __radd__ __iadd__
# 💡 কেন দরকার: numpy array তে arr1+arr2 কাজ করে কারণ __add__ define করা — Vector/Matrix class এও এই pattern।

# 📚 What you learned: Defining +, -, *, /, //, %, **, >>, <<, += operators for custom classes.
# Key concepts: __add__ __sub__ __mul__ __truediv__ __floordiv__ __mod__ __pow__ __rshift__ __lshift__ __radd__ __iadd__
# 💡 Why it matters: numpy's arr1+arr2 works because __add__ is defined — Vector/Matrix classes use the same pattern.
# =====================================================

# __add__
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __add__(self, other):
    return Complex(self.a + other.a, self.b + other.b)


c1 = Complex(1, 2)
c2 = Complex(2, 3)
print(c1 + c2)


# __sub__
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __sub__(self, other):
    return Complex(self.a - other.a, self.b - other.b)


c1 = Complex(1, 2)
c2 = Complex(2, 3)
print(c1 - c2)


# __mul__
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __mul__(self, other):
    return Complex(self.a * other.a, self.b * other.b)


c1 = Complex(1, 2)
c2 = Complex(2, 3)
print(c1 * c2)


# __truediv__
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __truediv__(self, other):
    return Complex(self.a / other.a, self.b / other.b)


c1 = Complex(1, 2)
c2 = Complex(2, 3)
print(c1 / c2)

# আসল complex number division হলে conjugate ব্যবহার করতে হয় (reference হিসেবে):
# class complex:
#   def __init__(self, a, b):
#       self.a = a
#       self.b = b
#   def __truediv__(self, other):
#       denominator = other.a**2 + other.b**2
#       real_part = (self.a * other.a + self.b * other.b) / denominator
#       imaginary_part = (self.b * other.a - self.a * other.b) / denominator
#       return Complex(real_part, imaginary_part)
# c1 = Complex(1, 2)
# c2 = Complex(2, 3)
# result = c1 / c2
# print(f"Result: {result.a} + {result.b}i")


# Operator overloading - custom __add__ with formatted string output
class Point:
  def __init__(self, i, j, k):
    self.i = i
    self.j = j
    self.k = k

  def __str__(self):
    return f"{self.i}+x,{self.j}+y,{self.k}+z"

  def __add__(self, x):
    return f"{self.i + x.i}+x,{self.j + x.j}+y,{self.k + x.k}+z"


v1 = Point(1, 2, 3)
v2 = Point(4, 5, 6)
print(v1 + v2)


# __floordiv__
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __floordiv__(self, v):
    return Complex(self.a // v.a, self.b // v.b)

  def __str__(self):
    return f"complex{self.a}, {self.b}"


c1 = Complex(1, 2)
c2 = Complex(2, 3)
print(c1 // c2)


# __mod__
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __mod__(self, v):
    # % অপারেটর মানে মডুলাস অপারেশন - দুই সংখ্যার ভাগশেষ বের করে
    # উদাহরণ: 5 % 2 = 1 (৫ কে ২ দিয়ে ভাগ করলে ভাগশেষ ১)
    return Complex(self.a % v.a, self.b % v.b)

  def __str__(self):
    return f"complex{self.a}, {self.b}"


c1 = Complex(1, 2)
c2 = Complex(2, 3)
print(c1 % c2)


# __pow__
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __pow__(self, v):
    return Complex(self.a**v.a, self.b**v.b)

  def __str__(self):
    return f"complex{self.a}, {self.b}"


c1 = Complex(1, 2)
c2 = Complex(2, 3)
print(c1**c2)


# __rshift__ (right shift)
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __rshift__(self, v):
    return Complex(self.a >> v.a, self.b >> v.b)

  def __str__(self):
    return f"complex{self.a}, {self.b}"


# 1 এর binary ধরা হলো 1000 (4 bit), একবার right shift করলে 0100 = কম হয়ে যায়
c1 = Complex(1, 4)
c2 = Complex(1, 2)
print(c1 >> c2)

# 4 এর binary: 100
# 4 >> 2 অর্থাৎ 2 বিট ডানে শিফট:
# 100 -> 010 (= 2) -> 001 (= 1)


# __lshift__ (left shift)
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __lshift__(self, v):
    return Complex(self.a << v.a, self.b << v.b)

  def __str__(self):
    return f"complex({self.a}, {self.b})"


c1 = Complex(1, 2)
c2 = Complex(2, 3)
print(c1 << c2)

# 1 << 2 কিভাবে কাজ করে:
# 1 এর binary: 0001
# বাম দিকে 2 ঘর শিফট করলে: 0100 = 4
# তাই 1 << 2 = 4
#
# 2 << 3 কিভাবে কাজ করে:
# 2 এর binary: 0010
# বাম দিকে 3 ঘর শিফট করলে: 10000 = 16
# তাই 2 << 3 = 16


# __radd__
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __radd__(self, v):
    return Complex(self.a + v.a, self.b + v.b)

  def __add__(self, v):
    # __radd__ এর পাশাপাশি __add__ ও রাখা হলো, কারণ একই type এর দুটো object
    # যোগ করলে python প্রথমে __add__ খোঁজে
    return Complex(self.a + v.a, self.b + v.b)

  def __str__(self):
    return f"complex({self.a}, {self.b})"


c1 = Complex(1, 2)
c2 = Complex(2, 3)
print(c1 + c2)


# __iadd__ (+=)
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __iadd__(self, v):
    # __iadd__ মেথড += অপারেটরের জন্য ব্যবহৃত হয়
    return Complex(self.a + v.a, self.b + v.b)

  def __str__(self):
    return f"complex({self.a}, {self.b})"


c1 = Complex(1, 2)
c2 = Complex(2, 3)
c1 += c2
print(c1)


# __sub__ (subtraction operation)
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __sub__(self, v):
    return Complex(self.a - v.a, self.b - v.b)

  def __str__(self):
    return f"complex({self.a}, {self.b})"


c1 = Complex(1, 2)
c2 = Complex(2, 3)
c3 = c1 - c2
print(c3)


# __mul__ (for *=)
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __mul__(self, v):
    return Complex(self.a * v.a, self.b * v.b)

  def __str__(self):
    return f"complex({self.a}, {self.b})"


c1 = Complex(1, 2)
c2 = Complex(2, 3)
c3 = c1 * c2
print(c3)


# __truediv__ (for /=)
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __truediv__(self, v):
    return Complex(self.a / v.a, self.b / v.b)

  def __str__(self):
    return f"complex({self.a}, {self.b})"


c1 = Complex(1, 2)
c2 = Complex(2, 3)
print(c1 / c2)


# __floordiv__ (for //=)
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __floordiv__(self, v):
    return Complex(self.a // v.a, self.b // v.b)

  def __str__(self):
    return f"complex({self.a}, {self.b})"


c1 = Complex(1, 2)
c2 = Complex(2, 3)
c3 = c1 // c2
print(c3)


# __mod__ (for %=)
class Complex:
  def __init__(self, a, b):
    self.a = a
    self.b = b

  def __mod__(self, v):
    # % অপারেটর ব্যবহার করা হয়েছে, তাই __mod__ মেথড লাগবে
    return Complex(self.a % v.a, self.b % v.b)

  def __str__(self):
    return f"complex({self.a}, {self.b})"


c1 = Complex(1, 2)
c2 = Complex(2, 3)
print(c1 % c2)


# =====================================================
