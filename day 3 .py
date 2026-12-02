# Print hello world

print("hello world")

# To find greatest no

a = 10
b = 20
print ('greatest number is ',max(a,b))

# Age  classification

age = int(input("Enter your age: "))

if age >= 18:
    print("allowed")
else:
    print("not allowed")

# Age criteria
    
age = int(input("Enter your age: "))
criteria = 18
if age >= criteria:
    print ("you are eligible to vote")
else:
    print("you are not eligible to vote")

# Bank balance

min_balance = 2000
balance = 9000
withdraw = int (input("Enter the amount of Withdraw:"))

remaining_balance = balance - withdraw
if remaining_balance >= min_balance:
    print ("withdrawal successfull")
else:
    print ("withdrawal failed due to insufficient balance")

# Calculator with choice to make for different operation 

num1 = int(input("enter first no:"))
num2 = int(input("enter second no:"))

choice = input("enter your choice from 1-4:")
  
if choice =="1":
     print ("print addition of 2 numbers is :",num1+num2)
elif choice =="2":
     print("print subtraction of 2 numbers is :",num1-num2)
elif choice =="3":
     print("print multiplication of 2 numbers is :",num1*num2)
elif choice =="4":
        print("print division of 2 numbers is :",num1/num2)
else:
    print("Invalid choice")      

# Bank case problem

balance= 12000
min_bal = 1000

ask = int(input("Welcome to the Bank !! enter your choice from 1-4: "))

match ask:
    case 1:
        withdraw = int(input("Enter the amount you want to withdraw: "))
        
        if (withdraw <= 0):
                print("You have entered an invalid input.")
        
        else :    
        
            if (balance - withdraw <= min_bal):
                print("Card Declined ! you may use up your minimum balance")
            else:
                balance = balance - withdraw
                print(f'Your remaining balance is {balance}') 

    case 2:
        deposit = int(input("Enter the amount you want to deposit: "))
        
        if (deposit <= 0):
                print("You have entered an invalid input.")
        
        else :    
            balance = balance + deposit
            print(f'Your remaining balance is {balance}')

    case 3:
        print(f'Your remaining balance is {balance}')

    case 4:
        print("Thankyou for using our Bank. See you soon !!")



# Other code

balance = 10000
min_balance = 2000

ask = int(input("Welcome to the Bank !! \nPress 1 to Withdraw \nPress 2 to Deposit \nPress 3 to Check Balance \nPress 4 to Exit \n  "))


match ask:
    case 1:
        withdraw = int(input("Enter the amount you want to withdraw: "))
        
        if (withdraw <= 0):
                print("You have entered an invalid input.")
        
        else :    
        
            if (balance - withdraw <= min_balance):
                print("Card Declined ! you may use up your minimum balance")
            else:
                balance = balance - withdraw
                print(f'Your remaining balance is {balance}') 

    case 2:
        deposit = int(input("Enter the amount you want to deposit: "))
        
        if (deposit <= 0):
                print("You have entered an invalid input.")
        
        else :    
            balance = balance + deposit
            print(f'Your remaining balance is {balance}')

    case 3:
        print(f'Your remaining balance is {balance}')

    case 4:
        print("Thankyou for using our Bank. See you soon !!")


#  Bank example using function (def) like deposite and withdrawal

balance = 8000

def deposite():
    global balance
    amount = int(input("Enter deposit amount: "))
    balance = balance + amount
    print("Amount deposited successfully")
    print("Available Balance:", balance)


def withdraw():
    global balance
    amount = int(input("Enter withdraw amount: "))

    if amount <= balance:
        balance = balance - amount
        print("Amount withdrawn successfully")
        print("Available Balance:", balance)
    else:
        print("Insufficient Balance!")


while True:
    print("\n----- BANK MENU -----")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Show Balance")
    print("4. Exit")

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

