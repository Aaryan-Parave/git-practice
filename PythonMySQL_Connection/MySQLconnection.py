import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Enter the password",
        database = "employeedb"
    )

    if connection.is_connected():
        cursor = connection.cursor()
        print("Connected to MySQL database")

        # insert_query = """Insert into employees(FirstName, LastName, Email, Salary, Gender, DepartmentID) 
        #                     values(%s, %s, %s, %s, %s, %s);"""
        # values =[ ('Manish','samal','Manish@gmail.com',67000,'M',4),
        #           ('Jitendra','bhuvan','Jitendra@gmail.com',58000,'M',3)]
        # cursor.execute(insert_query, values)
        # Update Employees set 

        # Query to execute
        query = """select e.employeeID, e.firstname, e.lastname,ep.projectid, p.projectname from employees e 
                    join employee_project ep
                    on e.employeeid = ep.employeeid
                    join projects p on ep.projectid = p.projectid;
                """

        ## Printing Table 
        cursor.execute(query)
        result = cursor.fetchall()
        for row in result:
            print(row)

        # connection.commit()          # Execute the Query in the MySQl
except Error as e:
    print("Error Occured:", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
    print("MySQL connection is closed")
