# OOP CONCEPTS

# using class person to print name and age of aa person
class person:
 dept = "IT"

 def __init__ (self,name,age): 
    self.name = name
    self.age = age

 def getage(self):  #camel case
   return self.age

p1 = person("abc",29)
p2 = person("pqr",21)

p_name = p1.name

print("name = ",p_name)

age_p2 = p2.getage() # get age using function
print(age_p2)

p_dept = p2.dept
print(p2.dept)

# creating a class circle to find area and perimeter of circle
rad = int(input("Enter the radius: "))

class circle:
    pi = 3.14

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return self.pi * (self.radius ** 2)


circle_1 = circle(rad)
print(circle_1.area())

import math

class circle:
   def __init__(self ,radius):
      self.radius = radius

   def perimeter (self):
      return round (2 * math.pi * self.radius,2) # round function
rad = int (input('enter the radius:'))
circle_2 = circle(rad)

print("perimeter of circle:",circle_2.perimeter())

class course_info:
    college_name = "saraswati college of engineering"

    def __init__(self, course_name, number):
        self.course_name = course_name
        self.number = number

    def showinfo(self):
        print(f"my course is {self.course_name} of duration {self.number} at {self.college_name}")


my_course = course_info("IT", 4)
my_course2 = course_info("AIML",22)
my_course2.showinfo()

# create class bankaccount with accountno and balance 
class bankaccount:
   def __init__(self,account_no,balance):
      self._account_no = account_no # private variable
      self.balance = balance

   def deposite (self,amount):
      self.balance = self.balance + amount
      print("balance =",self.balance)

account_no = int(input("enter the account no: "))
balance = float(input("enter the initial balance: "))
amount = float(input("enter the deposit amount: "))

b1 = bankaccount(account_no, balance)
b1.deposite(amount)

# mam example
class bankaccount:
   def __init__(self,account_no,balance):
      self._account_no = account_no # private variable
      self.balance = balance

   def deposite (self,amount):
      self.balance = self.balance + amount
      print("balance =",self.balance)

# account input
account_no = 1000
balance = 200
amount = 300

my_account = bankaccount(account_no, balance)
my_account.deposit(amount)