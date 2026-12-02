# Employee management system  using menu  driven program
'''
class Employee:
    def __init__(self, emp_id,dept_name,emp_name,salary):
        self.emp_id = emp_id
        self.dept_name = dept_name
        self.emp_name = emp_name
        self.salary = salary

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Department Name:", self.dept_name)
        print("Employee Name:", self.emp_name)
        print("Salary:", self.salary)
        print("-" * 20)


class EmployeeManagementSystem:
    def __init__(self):
        self.employees_list = []

    def add_employee(self, emp_id, dept_name, emp_name, salary):
        if self.find_employee(emp_id) is not None:
            print(f"Employee with Employee ID {emp_id} already exists.")
            return False
        employee = Employee(emp_id, dept_name, emp_name, salary)
        self.employees_list.append(employee)
        print("Employee added successfully.")
        return True

    def display_employees(self):
        if not self.employees_list:
            print("No employee records found.")
            return
        for employee in self.employees_list:
            employee.display()

    def find_employee(self, emp_id):
        for employee in self.employees_list:
            if employee.emp_id == emp_id:
                return employee
        return None

    def delete_employee(self, emp_id):
        employee = self.find_employee(emp_id)
        if employee is None:
            print(f"Employee with Employee ID {emp_id} not found.")
            return False
        self.employees_list.remove(employee)
        print(f"Employee with Employee ID {emp_id} deleted.")
        return True


def main():
    system = EmployeeManagementSystem()
            
    system.add_employee(1, "IT", "John", 50000)
    system.add_employee(2, "HR", "Jane", 60000)
        

    while True:

        
        print("\n--- Employee Management Menu ---")
        print("1. Add Employee")
        print("2. Find Employee")
        print("3. Display All Employees")
        print("4. Delete Employee")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            emp_id = int(input("Enter Employee ID: "))
            dept_name = input("Enter Department Name: ").strip()
            emp_name = input("Enter Employee Name: ").strip()
            salary = float(input("Enter Salary: "))
            system.add_employee(emp_id, dept_name, emp_name, salary)

        elif choice == "2":
            emp_id = int(input("Enter Employee ID to search: "))
            found_employee = system.find_employee(emp_id)
            if found_employee:
                print("\nEmployee Found:")
                found_employee.display()
            else:
                print("Employee not found.")

        elif choice == "3":
            print("\nAll Employees:")
            system.display_employees()

        elif choice == "4":
            emp_id = int(input("Enter Employee ID to delete: "))
            system.delete_employee(emp_id)

        elif choice == "5":
            print("Exiting program.")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
'''
# make a shpping cart program 

products = {
    1: {"name": "laptop", "price": 80000},
    2: {"name": "mobile", "price": 20000},
    3: {"name": "headphones", "price": 4000}
}

def calculate_total(cart):
    total = 0
    for item in cart:
        pid = item["product_id"]
        qty = item["quantity"]
        total += products[pid]["price"] * qty
    return total

cart = []

print("1. Laptop - 80000")
print("2. Mobile - 20000")
print("3. Headphones - 4000")

while True:
    pid = int(input("\nEnter Product ID (0 to exit): "))
    if pid == 0:
        break
    if pid in products:
        qty = int(input("Enter quantity: "))
        cart.append({"product_id": pid, "quantity": qty})
    else:
        print("Invalid ID")

print("\nTotal Bill:", calculate_total(cart))
