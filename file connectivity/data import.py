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
      insert_query = "INSERT INTO Employees(FirstName,LastName,Email,Salary,Gender,DepartmentID) VALUES('virat','kohli','pqr@gmail.com',20000,'m',1)"
      cursor.execute(insert_query)
      connection.commit()

except Error as e:
   print(f"Error occurred - {e}")


finally:
   if 'connection' in locals() and connection.is_connected():
      cursor.close()
      connection.close()
      print("connection closed")
        