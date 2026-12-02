''' 
# Any number table

num = int (input ("enter the number which table do u want"))

for i in range (1,11):
    print(f' {num} x {i} = {num*i} ')
    i+=1


# Swapping of 2 no

a = int(input("enter the 1 no"))
b = int(input("enter the 2 no"))

print(f'A is {a} and B is {b}')

temp = a
a=b
b=temp

print(f'A is {a} and B is {b}')

no1 = 10
no2 = 20
no3 = 30

# Which is the greatest no

if no1 >no2 and no1 > no3:
   print("greater no -",no1)
elif no2 >no1 and no2 > no3:
   print("greater no -",no2)
else:
   print("greater no -",no3)
   '''
'''
# Conversion of temperature

celsius = float(input("enter the temperature in celsius:"))
fahrenheit = ( celsius*9/5) + 32
print (f'the temperature in fahrenheit is {fahrenheit}') 

'''
'''
#  Identidication of vowel

text = input("enter the string:")
vowels ="aeiou"
cnt = 0
vowellist = []

for char in text:
    if char in vowels:
        vowellist.append(char)
        cnt += 1
        
print(f' no of vowel in the string: {cnt}')
print(f' vowel found: {vowellist}')

'''
'''
# Unique vowel

text = input("enter the string:")
vowels ="aeiou"
cnt = 0
vowellist = []

for char in text:
    if char in vowels:
        if char not in vowellist:
         vowellist.append(char)
        cnt = cnt + 1
        
print(f' no of vowel in the string: {cnt}')
print(f' vowel found: {vowellist}')
'''

'''
#Print and add only no divisiblility by 5

num_list = [34,45,90,55,80,12]
lst_5 = []

for num in num_list:
 if num % 5 == 0:
   lst_5.append(num)
   print(lst_5)


# Only unique no divisiblility by 

num_list = [35,45,45]

unique_lst= list(set(num_list))
print(unique_lst)
'''
'''
# If the year is leap year or not

leap_year = int (input("enter the year:"))

if (leap_year % 4 == 0 ):
    print(f'{leap_year} it is a leap year:')

else:
    print(f'{leap_year}  It is not a leap_year:')

# Star pattern

for row in range(1,6):
    for num in range(row ):
        print(num +1 ,end = "")
    print("\n")

    '''
'''
# Make the number reverse

num = 12321
rev_num = 0
temp = num
while num > 0:
    digit = num % 10
    rev_num = rev_num * 10 + digit
    num = num // 10

print("num = ",num)
print("rev no = ",rev_num)

# No is palindrome

if rev_num == temp:
    print ("no is palindrome")
else:
    print("no is not palindrome")
    '''
'''
# Sum of 1-10 n number

sum = 0

for i in range(1, 11):
    sum += i
print("Sum =", sum)

# The user will decied the sum of  no 
 
num = int(input("enter the no"))
sum = 0 
for i in range (1,num+1):
    sum = sum + i
print("the sum of natural no",sum)
'''
'''
# Greatest no in the list

numbers = [10, 34, 78, 23]
largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("The greatest number is:", largest)

# Smallest no in the list

numbers = [10, 34, 78, 23]
smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("The smallest number is:", smallest)

# Count of even no and odd no

num_lst = [10, 34, 78, 23, 15, 8]

even_count = 0
odd_count = 0

for num in num_lst:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Count of even numbers:", even_count)
print("Count of odd numbers:", odd_count)

# Make function of add,sub,mul,div 

def add(a,b):
    return a + b

def sub(a,b):
    return a - b

def mul(a,b):
    return a * b

def div(a,b):
    return a / b

num1 = int (input("enter the num 1:"))
num2 = int (input("enter the num 2 "))

choice = int(input("Enter 1 for add, 2 for sub, 3 for mul, 4 for div: "))

match choice:
    case 1:
        result = add(num1, num2)
    case 2:
        result = sub(num1, num2)
    case 3:
        result = mul(num1, num2)
    case 4:
        result = div(num1, num2)

print("The result is:", result)
'''
'''
#  Using function make a celsius and fahrenheit

def cel_to_fah(celsius):
    return (celsius*9/5)+ 32

ask = cel_to_fah(0)

print(ask)

# Area of circle
rad = int(input("enter the radius"))

def area_of_circle(r):
    return(3.14*r*r) 
ask = area_of_circle(2)
print(ask)
'''
# Mam area of circle using default parameter

rad = int(input("enter the radius"))# pi is default parameter

def area_of_circle(r,pi=3.14):
 area = pi*r*r 
 print ("area of circle",area)
area_of_circle(rad)

# Simple interest using default parameter

rate = int(input("enter the rate"))
time = int(input("enter the time"))
def simple_int(p, rate, time):
    simple = (p * rate * time) / 100
    return simple

amount = simple_int(1000,rate,time)

print("Simple Interest:", amount)

# Country capital dictionary

country_capitals = {
    "USA": "Washington, D.C.",
    "Canada": "Ottawa",
    "India": "New Delhi",
    "Japan": "Tokyo",
    "Nepal": "Kathmandu"
}

print(country_capitals.keys())
print(country_capitals.values())

# Making function for the dictionary

def getcapital(country_capitals, country):
    capital = country_capitals.get(country)
    print("Capital =", capital)

getcapital(country_capitals, "India")

# Make a student dictionary and print roll no
stud_1 = {
   "name":"abc",
   "age":18,
   "rollno": 3
}

print(stud_1.get("rollno"))