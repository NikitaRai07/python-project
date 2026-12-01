'''# using class to create a calculator
class calculator:
    def __init__(self,a,b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def sub(self):
        return self.a - self.b

    def mul(self):
        return self.a * self.b

    def div(self):
        if self.b != 0:
         return self.a / self.b
        else:
            return "cannot be divide by zero"

        
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))  

c1 = calculator (num1,num2)

print("addition:",c1.add())
print("Subtraction:",c1.sub())
print("multiplication:",c1.mul())
print("division:",c1.div())
'''

import math

class shape: # parent class
  def cal_area(self):
    pass
  def cal_perimeter(self):
    pass

class circle(shape): #   child class
    def __init__(self,radius):
        self.radius = radius

    def cal_area(self):
        return math.pi * self.radius **2

    def cal_perimeter(self):
        return 2 * math.pi * self.radius

radius = float(input("enter the radius of circle:"))

c1 = circle(radius)
print("area of circle:", round(c1.cal_area(), 2))# round function is used to round upto 2 value
print("perimeter of circle: ", round(c1.cal_perimeter(), 2))