# data import from university_db

import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "it@123",
        database = "university_db"
    )

    if connection.is_connected():
        cursor = connection.cursor()

        insert_query = "INSERT INTO Students(student_id,student_name,gender,city,dept_id,admission_year) VALUES (8,'Divya Singh','Female','Mumbai',3,2020)"
        cursor.execute(insert_query)
        connection.commit()
        
        
except Error as e:
 print(f"Error occurred - {e}")


finally:
   if 'connection' in locals() and connection.is_connected():
      cursor.close()
      connection.close()
      print("connection closed")