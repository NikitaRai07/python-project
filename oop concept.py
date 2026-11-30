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
      return 2 * math.pi * (self.radius)

rad = int (input('enter the radius:'))
circle_2 = circle(rad)

print("perimeter of circle:",circle_2.perimeter())