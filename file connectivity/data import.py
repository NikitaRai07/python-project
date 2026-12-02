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

except Error as e:
    print("error while connecting to MYSQL",e)

finally:
    if 'connection' in locals() and connection.is_connected():
        
        cursor.close()
        connection.close()
        print("MySQL connection is closed")