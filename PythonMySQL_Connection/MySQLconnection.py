import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "EnterYourPassword",
        database = "employeedb"
    )

    if connection.is_connected():
        cursor = connection.cursor()
        print("Connected to MySQL database")

        insert_query = "Insert into employees(FirstName, LastName, Email, Salary, Gender, DepartmentID) value ('Amar','kondha','amar@gmail.com',58000,'M',3);"
        cursor.execute(insert_query)
        cursor.execute("SELECT * from employees")
        for row in cursor:
            print(row)
        
        # cursor.execute("SELECT DATABASE()")
        # record = cursor.fetchone()
        # print("You're connected to database: ", record)
except Error as e:
    print("Error Occured:", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
    print("MySQL connection is closed")
