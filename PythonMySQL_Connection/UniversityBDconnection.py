import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Enter your password",
        database = "university_db"
    )

    if connection.is_connected():
        print("University_DB is connected Properly\n")
        cursor = connection.cursor()

        #       Selection operation 
        # query = """select * from students where student_name = "Rahul";
        #             update students set student_name = "Manmohan"
        #             where student_id = 107;
        #             select * from students;
        #         """

        #       Update Query
        #  """update students set admission_year = 2022
        #     where student_name = "Rohan";
        #     """

        #       Using like 
        # select * from students where student_name like 'A%';

        #         Group by having
        #     select city, count(*) as total_students from students
        #     group by city
        #     having total_students >3;

        # #       SubQueries
            #SELECT * FROM Enrollments
            # WHERE marks=(
            #     SELECT MAX(marks)
            #     FROM Enrollments
            # );
            
        #       Stored procedure: call GetAllstudents; 

        #       Joins
            # SELECT s. student_name, c.course_name, e.marks FROM Students s
            # JOIN Enrollments e
            # ON s.student_id=e.student_id
            # JOIN Courses c
            # ON c.course_id=e.course_id;



        query = """select city, count(*) as total_students from students
                    group by city
                    having total_students >3;
                    """
        cursor.execute(query)

        result = cursor.fetchall()
        for rows in result:
            print(rows)


        # connection.commit()   # run in the MySQL
except Error as e:
    print("Error: ", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
    print("\nConnection is closed")