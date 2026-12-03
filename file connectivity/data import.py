# data import from mysql db

import mysql.connector
from mysql.connector import Error

try:
   connection = mysql.connector.connect(
      host = "localhost",
      user = "root",
      password = "it@123",
      database = "employeedb"
    )

   if connection.is_connected():
      cursor = connection.cursor()
      '''insert_query = "INSERT INTO Employees(FirstName,LastName,Email,Salary,Gender,DepartmentID) VALUES('virat','kohli','pqr@gmail.com',20000,'m',1)"
      cursor.execute(insert_query)
      connection.commit()'''
   # /////////////adding new row in dept table using values /////////

   '''insert_query = """insert into departments (departmentid,departmentname , location) values(%s,%s,%s)"""
   values = ("7","comp","pune")
   cursor.execute(insert_query,values)
   connection.commit()'''

# ////////adding multiple rows /////
   '''insert_query = """insert into departments (departmentid,departmentname , location) values(%s,%s,%s)"""
   values = [
   ("8","social media","mumbai"),
   ("9","pr","pune"),
   ("10","ngo","bangalore")
]
   cursor.executemany(insert_query,values)
   connection.commit()'''

# ////////update rows //////////

   '''query = "update Employees set LastName = 'sharma' where FirstName ='Sneha'"
   cursor.execute(query)
   connection.commit()'''

# ////////delete rows//////////
   # error foreign key constraint
   '''
   parent_query = "delete from Employee_Project where EmployeeId = 1"
   cursor.execute(parent_query)
   connection.commit()

   query = "delete from Employees where FirstName = 'rahul'"
   cursor.execute(query)
   connection.commit()'''

# //////////fetch all /////////
   '''
   cursor.execute("select * from departments")
   myresult = cursor.fetchall()
   for data in myresult:
      print (data)
   '''

# //////////order by ////////////

   query = "select * from Employees order by FirstName "
   cursor.execute(query)
   myresult = cursor.fetchall() 
   for data in myresult:
      print(data)


# ///////////Join ////////////

   query = """ select e.EmployeeID,
                    e.FirstName , e.LastName ,
                    p.ProjectID,
                    p.ProjectName
                    from employees e
                    join employee_project ep
                    on e.EmployeeID = ep.EmployeeID
                    join projects p
                    on p.ProjectID= ep.ProjectID;"""
   cursor.execute(query)
   myresult = cursor.fetchall()
   for data in myresult:
            print(data)


except Error as e:
 print(f"Error occurred - {e}")


finally:
   if 'connection' in locals() and connection.is_connected():
      cursor.close()
      connection.close()
      print("connection closed")
        