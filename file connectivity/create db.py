# create a new db ,new table ,drop table script,drop db script

import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "it@123"
        # database = "temporary_db"
    )

    if connection.is_connected():
        cursor = connection.cursor()
    # database drop
    cursor.execute("DROP DATABASE IF EXISTS temporary_db")
    print("Database dropped successfully!")

        
    # create db
    '''
         cursor.execute("CREATE DATABASE IF NOT EXISTS temporary_db")
         print("Database created successfully!")

        cursor.execute("use temporary_db")
        '''
    # Drop existing table
    '''
        cursor.execute("DROP TABLE IF EXISTS users")
        print("Table dropped successfully!")'''


    '''create_table_query = CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        '''
        
        # cursor.execute(create_table_query)
        # print("Table crested successfully!")
    
except Error as e:
 print(f"Error occurred - {e}")


finally:
   if 'connection' in locals() and connection.is_connected():
      cursor.close()
      connection.close()
      print("connection closed")