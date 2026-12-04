import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Enter your password"
    )

    if connection.is_connected():
        print("The Connection is established successfully!\n")
        cursor = connection.cursor()

        # Create Database TempDB
        query = "Use TempDB"
        cursor.execute(query)
        # Create Table Temp_Table(tempId int primary key, Name varchar(50), Age int)
        # Insert into temp_table Values(1, "Balraam", 15), (2, "Mohan", 98)
        # drop table temp_Table
        query = """drop database tempDb"""
        cursor.execute(query)

        # connection.commit()
    
except Error as e:
    print("Error Occured: ",e)
finally:
    if 'connnection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
    print("\nConnection is closed")
