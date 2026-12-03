import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Enter the password",
        database = "university_db"
    )

    if connection.is_connected():
        print("University_DB is connected Properly")

except Error as e:
    print("Error: ", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        connection.close()
    print("Connection is closed")