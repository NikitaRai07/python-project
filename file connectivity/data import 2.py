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
    '''insert_query = """insert into Courses (course_id,course_name , credits) values (%s,%s,%s)"""
       values = [
       ("9","DSA","2"),
       ("10","SQL","6"),
       ("11","WT","3")]
    cursor.executemany(insert_query,values)
    connection.commit()'''

# ////////update rows //////////

    '''query = "update Students set city = 'thane' where student_name ='Pooja Kadam'"
       cursor.execute(query)
       connection.commit()'''

 # ////////delete rows//////////
   # error foreign key constraint
    '''
    parent_query = "DELETE FROM enrollment WHERE marks=85 "
    cursor.execute(parent_query)
    connection.commit()

    query = "DELETE FROM students WHERE student_name='Rahul Sharma'"
    cursor.execute(query)
    connection.commit()
  '''
# //////////fetch all /////////
    '''
    cursor.execute("select * from Courses")
    myresult = cursor.fetchall()
    for data in myresult:
      print (data)
   
    '''
# //////////order by ////////////
    '''
    query = "select * from Students order by student_name "
    cursor.execute(query)
    myresult = cursor.fetchall() 
    for data in myresult:
      print(data)

'''
# ///////////Join ////////////
    
    query = """select s.student_name,c.course_name,e.marks 
            from students s 
            join  enrollment e 
            on s.student_id=e.student_id
            join courses c 
            on c.course_id=e.course_id ;"""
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