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
# ////// insert in the table /////////
    '''insert_query = "INSERT INTO Students(student_id,student_name,gender,city,dept_id,admission_year) VALUES (8,'Divya Singh','Female','Mumbai',3,2020)"
        cursor.execute(insert_query)
        connection.commit()'''
    
# /////////////adding new row in dept table using values ////////
    '''insert_query = """insert into Courses (course_id,course_name , credits) values(%s,%s,%s)"""
       values = ("8","AIML","5")
       cursor.execute(insert_query,values)
       connection.commit()  '''

# ////////adding multiple rows /////
    insert_query = """insert into Courses (course_id,course_name , credits) values (%s,%s,%s)"""
    values = [
   ("9","DSA","2"),
   ("10","SQL","6"),
   ("11","WT","3")
]
    cursor.executemany(insert_query,values)
    connection.commit()

    
except Error as e:
 print(f"Error occurred - {e}")


finally:
   if 'connection' in locals() and connection.is_connected():
      cursor.close()
      connection.close()
      print("connection closed")