# Using try and except in the bank code

balance = 8000

def deposite():
    global balance
    amount = int(input("Enter deposit amount: "))
    
    if amount > 0:
        balance = balance + amount
        print("Amount deposited successfully")
        print("Available Balance:", balance)
    else:
        print("Enter a valid deposit amount!")


def withdraw():
    global balance
    amount = int(input("Enter withdraw amount: "))

    if amount > 0:
        if amount <= balance:
            balance = balance - amount
            print("Amount withdrawn successfully")
            print("Available Balance:", balance)
        else:
            print("Insufficient Balance!")
    else:
        print("Enter a valid withdrawal amount!")


while True:
    print("\n----- BANK MENU -----")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show Balance")
    print("4. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            deposite()

        elif choice == 2:
            withdraw()

        elif choice == 3:
            print("Available Balance:", balance)

        elif choice == 4:
            print("Thank you for using our Bank!")
            break

        else:
            print("Invalid choice! Please try again.")

    except ValueError:
        print("Please enter numeric value only!") # This code is written for showing the we can only put numerical value in it but other code it was showing error when we put string value in 

# No division and what all error can come

try:
    num = int (input("Enter any no:"))
    result = 100/num     

    print (" result =", result)
except ZeroDivisionError:
    print("Dont enter 0 ,it will give an error")
except ValueError:
    print("Please enter numeric value.")
except NameError:
    print("Variable is not declared.")
finally:
    print("in finally block")

# Using isrunning in bank problem

balance = 12000
min_bal = 1000
isRunning = True

while isRunning:
    print("\n 1.withdraw")
    print("   2.deposit")
    print("   3.check balance")
    print("   4. exit")

    ask = int(input(
        "Welcome to the Bank!! Enter your choice from 1-4: "))

    match ask:
        case 1:
            withdraw = int(input("Enter the amount you want to withdraw: "))

            if withdraw <= 0:
                print("You have entered an invalid input.")

            elif balance - withdraw < min_bal:
                print("Card Declined! You cannot use your minimum balance.")

            else:
                balance -= withdraw
                print(f"Your remaining balance is ₹{balance}")

        case 2:
            deposit = int(input("Enter the amount you want to deposit: "))

            if deposit <= 0:
                print("You have entered an invalid input.")

            else:
                balance += deposit
                print(f"Your remaining balance is ₹{balance}")

        case 3:
            print(f"Your remaining balance is ₹{balance}")

        case 4:
            print("Thank you for using our Bank. See you soon!!")
            
            isRunning = False
  
# For loop example for print no upto 0-4( as well as even odd print of no)

for x in range (5):
    print ("hello world")
    print (x) 
    # will start from 0-4

sum = 0
for x in range (11,21,2):
    sum = sum + x
    print(x)
print("sum =",sum)

# for odd no (11+2)=13 that is why at the end 2 is written (11,21,2)
# for even no (10+2)=12 that is why at the end 2 is wriien (10,21,2)


# Making student list to make the change given by mam

student_list =["neha","amit","john","seema"]
print(student_list)
student_list[2]="jaanvi"
print(student_list[2])

for student in student_list:
 print(student)
 

# Question given by mam to make employee list(append,remove,delete)

employee_list = ["neeraj","divya","sid","raj"]
print(employee_list)

print ("after adding ram")
employee_list.append("ram")
print(employee_list)

print("removing sid")
employee_list.remove("sid")
print(employee_list)

print("removing divya")
del employee_list[1]
print(employee_list)

# Using decorator function 

def deco_expample(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

# syntax is like greet = decorator(greet).decorator calls other
# function wrapper (user defined) and call greet

@deco_expample
def greet():
    print("hello world")

greet()
          
# Different example of decorator

def changecase(func):
    def myinner():
        return func().upper()
    return myinner

@changecase
def myfunction():
    return "hello world"
print(myfunction())

@changecase
def otherfunct():
    return "bye bye"
print(otherfunct())


# log in python(to study)


# Student dictionary

student_dict ={
    "roll_no"  : 29,
    "name": "sid",
    "std" : 8,
    "marks": 86,
    # "marks": 90 it will not give error but will overwrite the values
} 

# Print only marks 

student_dict["marks"] = 64
print(student_dict)

# Making roll as a function 

roll =student_dict["roll_no"]
print("roll no =",roll)

roll_get = student_dict.get("roll_no")
print("by using get function roll no =",roll_get)



# Adding new key value pair

student_dict["school"] = "Sarswati" 
print(student_dict)

# Getting all keys

allkeys = student_dict.keys()
print(allkeys)

# Getting all values

allvalues = student_dict.values()
print(allvalues)


# Using for loop to get all keys

for student_keys in student_dict.keys():
    print(student_keys)

# Using for loop to get all values

for student_values in student_dict.values():
    print(student_values)

# New dictionary of employee table

employee_dict = {
    "emp_id" : 1,
    "emp_name" : "raj sharma",
    "emp_dept" : "it",
    "emp_salary" : 50000,
    "emp_exp" :4
}
# for name error remove the "" from the dept and run it

# QUESTION BY MAM
# Add new key value pair emp_joindt :2025
employee_dict["emp_joindt"] = 2025
print(employee_dict)


# Print employees dept 
dept = employee_dict["emp_dept"]
print("employee dept =",dept)

# Print all keys one by one
for employee_keys in employee_dict.keys():
    print(employee_keys)

# Print all values one by one
for employee_values in employee_dict.values():
    print(employee_values)
