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

# import math and create a parentclass shape and child class circleto calculate area and perimeter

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

# create a parent class animal with attributes name no of legs and child class of dog

class animal:
    def __init__(self,name,no_of_legs):
        self.name = name
        self.no_of_legs = no_of_legs

class dog(animal):
    def __init__(self,name,no_of_legs,breed):
        super().__init__(name,no_of_legs)
        self.breed = breed

dog_name = "Max"
dog_legs = 4
dog_breed = "Golden Retriever"

d1 = dog(dog_name, dog_legs, dog_breed)
print(f"the dog {d1.name} has {d1.no_of_legs} legs and is a {d1.breed}.")

'''
'''
# use super class method

class company:  # parent class
    def get_company_name(self):
        print("in parent class company")
        return "google"


class employee(company):  # child class
    def __init__(self):
        print("in child class employee")

    def info(self):
        # calling the super class method using super() function
        c_name = super().get_company_name()
        print("abc works at", c_name)


# creating object of child class
e1 = employee()
e1.info()


# multiple level class inheritance

class vehicle: # base class
   def __init__(self,name):
       self.name = name
       print("in vehicle class")

class car(vehicle):
    # parent class
    def __init__(self, name, brand):
        super().__init__(name)
        self.brand = brand
        print("in car class")

class electric_car(car):# child class
    def __init__(self,name,brand,battery):
        super().__init__(name,brand)
        self.battery = battery
        print("in electric car class")

s_car = electric_car("model s","bmw","100kwh")
print(s_car.name, s_car.brand, s_car.battery)


# multi level class family inheritance

class family:
    def family_info(self):
        print("Inside family class")

class father(family):
    def father_info(self):
        print("Inside father class")

class mother(family):
    def mother_info(self):
        print("Inside mother class")

class son(father, mother):
    def son_info(self):
        print("Inside son class")

s = son()
s.family_info()
s.father_info()
s.mother_info()
s.son_info()

# multiple inheritance example
class person:# parent class
    def person_info(self,name,age):
        print("inside person class")
        print("name",name,"age",age)

# parent class 2
class company:
  def company_info(self,company_name,location):
      print("inside comany class")
      print("name",company_name,"location",location)

# child class
class employee(person,company):
    def employee_info(self,skill,salary):
        print("inside employee class")
        print("salary",salary,"skill",skill)

# create object of employee
e = employee()
e.person_info("abc", 30)
e.company_info("Google", "bkc")
e.employee_info("Python Programming", 70000)
'''
'''
# hybrid inheritance

class vehicle:    # base class
    def vehicle_info(self):
        print("inside vehicle class ")

class car(vehicle):
    def car_info(self):
        print('inside car class')

class bike(vehicle):
    def bike_info(self):
        print("inside bike class")

# sport car can inherits properties of vechile and car
class sportcar(car,bike):
    def sportcar_info(self):
        print("inside sportcar class")

# create object
s_car = sportcar()

s_car.vehicle_info()
s_car.car_info()
s_car.bike_info()
s_car.sportcar_info()


# heirachial inheritance
class Vehicle:
    def info(self):
        print("This is vehicle")

class Car(Vehicle):#child 1
    def car_info(self,name):
        print("car name is:",name)

class Truck(Vehicle):
    def truck_info(self,name):
        print("truck name is:",name)


obj1 = Car()
obj1.info()
obj1.car_info("BMW")

obj2 = Truck()
obj2.info()
obj2.truck_info('Ford')

'''
'''
# Encapsulation example

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print("-" * 20)


class StudentManagementSystem:
    def __init__(self):
        self.students_list = []
        # HW
        # print menu(
        # 1.add student
        # find student
        # delete
        # exit) 

    def add_student(self, name, roll_no, marks):
        if self.find_student(roll_no) is not None:
            print(f"Student with Roll Number {roll_no} already exists.")
            return False
        student = Student(name, roll_no, marks)
        self.students_list.append(student)
        return True

    def display_students(self):
        if not self.students_list:
            print("No student records found.")
            return
        for student in self.students_list:
            student.display()

    def find_student(self, roll_no):
        for student in self.students_list:
            if student.roll_no == roll_no:
                return student
        return None


def main():
    system = StudentManagementSystem()
    system.add_student("sid", 1, 85)
    system.add_student("dom", 2, 30)

    # Search for a specific student
    found_student = system.find_student(1)
    if found_student:
        print("Student Found:")
        found_student.display()
    else:
        print("Student not found.")

    # Display all students
    print("All Students:")
    system.display_students()


if __name__ == "__main__":
    main()


# diplay student details using encapsulation make a menu driven program to add and display student

class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks)
        print("-" * 20)


class StudentManagementSystem:
    def __init__(self):
        self.students_list = []

    def add_student(self, name, roll_no, marks):
        if self.find_student(roll_no) is not None:
            print(f"Student with Roll Number {roll_no} already exists.")
            return False
        student = Student(name, roll_no, marks)
        self.students_list.append(student)
        print("Student added successfully.")
        return True

    def display_students(self):
        if not self.students_list:
            print("No student records found.")
            return
        for student in self.students_list:
            student.display()

    def find_student(self, roll_no):
        for student in self.students_list:
            if student.roll_no == roll_no:
                return student
        return None

    def delete_student(self, roll_no):
        student = self.find_student(roll_no)
        if student is None:
            print(f"Student with Roll Number {roll_no} not found.")
            return False
        self.students_list.remove(student)
        print(f"Student with Roll Number {roll_no} deleted.")
        return True


def main():
    system = StudentManagementSystem()
    
    system.add_student("sid", 1, 85)
    system.add_student("dom", 2, 30)

    while True:
        print("\n--- Student Management Menu ---")
        print("1. Add Student")
        print("2. Find Student")
        print("3. Display All Students")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            name = input("Enter Name: ").strip()
            roll_no = int(input("Enter Roll Number: "))
            marks = float(input("Enter Marks: "))
            system.add_student(name, roll_no, marks)

        elif choice == "2":
            roll_no = int(input("Enter Roll Number to search: "))
            found_student = system.find_student(roll_no)
            if found_student:
                print("\nStudent Found:")
                found_student.display()
            else:
                print("Student not found.")

        elif choice == "3":
            print("\nAll Students:")
            system.display_students()

        elif choice == "4":
            roll_no = int(input("Enter Roll Number to delete: "))
            system.delete_student(roll_no)

        elif choice == "5":
            print("Exiting program.")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
'''
# csv file handling

import csv 

with open("C:\\Users\\HP\\Documents\\college\\students.csv", newline="") as csvfile:
    data = csv.reader(csvfile,delimiter = ',')
    for row in data :
        print(' '.join(row))