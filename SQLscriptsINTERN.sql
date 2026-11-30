use student_registration;
select * from student;

drop table cources;

create database university_DB;
use university_db;


create table Department(
dept_id int primary key,
dept_name varchar(50) unique not null,
hod varchar(50)
);

create table students(
student_id int primary key,
Student_name varchar(50) not null,
gender enum('Male', 'Female'),
city varchar(10),
dept_id int,
admission_year int,
foreign key(dept_id) references Department(dept_id)
);

create table courses(
course_id int primary key,
course_name varchar(50),
credits int check(credits between 2 and 6)
);
desc courses;

create table Enrollments(
enroll_id int primary key,
student_id int,
course_id int,
marks int check(marks between 0 and 100),
foreign key(student_id) references Students(student_id),
foreign key(course_id) references courses(course_id)
);

insert into Department values
(1,'Computer Engineering','Dr Sharma'),
(2,'Information Technology','Dr Patil'),
(3,'Electronics','Dr Gupta'),
(4,'Mechanical','Dr Singh'),
(5,'Civil','Dr Kamble'),
(6,'Artificial Intelligence','Dr Deshmukh'),
(7,'Data Science','Dr Joshi'),
(8,'Cyber Security','Dr Kulkarni'),
(9,'Electrical Engineering','Dr More'),
(10,'Aerospace Engineering','Dr Shah');

drop TABLE courses;

INSERT INTO Students VALUES
(101,'Amit','Male','Mumbai',1,2023),
(102,'Priya','Female','Pune',2,2023),
(103,'Rahul','Male','Nashik',1,2022),
(104,'Sneha','Female','Mumbai',3,2021),
(105,'Rohan','Male','Nagpur',2,2023),
(106,'Neha','Female','Pune',4,2022),
(107,'Ajay','Male','Thane',1,2021),
(108,'Pooja','Female','Mumbai',7,2023),
(109,'Vikas','Male','Pune',7,2022),
(110,'Kiran','Female','Nashik',8,2021),
(111,'Arjun','Male','Mumbai',3,2023),
(112,'Reema','Female','Nagpur',4,2022),
(113,'Sagar','Male','Pune',5,2021),
(114,'Anjali','Female','Thane',6,2023),
(115,'Mohit','Male','Mumbai',8,2022);

INSERT INTO Courses VALUES
(1,'DBMS',4),
(2,'Operating Systems',4),
(3,'Java Programming',4),
(4,'Python Programming',4),
(5,'Data Structures',5),
(6,'Computer Networks',4),
(7,'Machine Learning',5),
(8,'AI Fundamentals',5),
(9,'Software Engineering',4),
(10,'Cloud Computing',4),
(11,'Cyber Security',4),
(12,'Big Data',5),
(13,'Statistics',3),
(14,'IoT',4),
(15,'Compiler Design',4);

INSERT INTO Enrollments VALUES
(1,101,1,85),
(2,102,2,90),
(3,103,3,78),
(4,104,4,88),
(5,105,5,76),
(6,106,6,81),
(7,107,7,93),
(8,108,8,89),
(9,109,9,72),
(10,110,10,84),
(11,111,11,67),
(12,112,12,91),
(13,113,13,86),
(14,114,14,79),
(15,115,15,95);

select * from students where student_name = "Rahul";
update students set student_name = "Manmohan"
where student_id = 107;
select * from students;

update students set admission_year = 2021
where student_name ="Rahul";
select * from students 
where admission_year = 2021;

SET SQL_SAFE_UPDATES = 0;

select * from students where student_name like 'A%';
select * from students where student_name like '%e%';
select * from students where student_name like 'K%';

select count(student_name) from students
where gender = 'Female';
select * from students
where gender = 'Female' and city = 'Mumbai';

select * from students order by student_name desc;
select * from enrollments;
select * from enrollments order by marks desc;

select max(marks) from enrollments;
select min(marks) from enrollments;
select avg(marks) from enrollments;
select sum(marks) from enrollments;

select dept_id, count(*) as total_students from students
group by dept_id;
select student_id, dept_id from students;

SELECT course_id,
COUNT(*) AS Total_Students
FROM enrollments
GROUP BY course_id;

select course_id, avg(marks) from enrollments
group by course_id;

select city, count(*) from students
group by city;
select city, count(*) as total_students from students
group by city
having total_students >3;

select course_id, avg(marks) as avg_marks from enrollments 
group by course_id having avg_marks >80;

SELECT * from enrollments WHERE student_id = 104;
SELECT * from enrollments;

DELETE from students WHERE student_id = 104;

DELETE from enrollments WHERE student_id = 104;


SELECT * FROM Enrollments
WHERE marks=(
	SELECT MAX(marks)
	FROM Enrollments
);

select * from students 
where city = (
		select city from students
        where student_name = 'Amit'
);
SELECT s. student_name,
d.dept_name
FROM Students S
INNER JOIN Department d
ON s.dept_id=d.dept_id;

SELECT s.student_name,
d.dept_name
FROM Students s
LEFT JOIN Department d
ON s.dept_id=d.dept_id;

SELECT s.student_name,
d.dept_name
FROM Students s
RIGHT JOIN Department d
ON s.dept_id=d.dept_id;

SELECT s. student_name, c.course_name, e.marks FROM Students s
JOIN Enrollments e
ON s.student_id=e.student_id
JOIN Courses c
ON c.course_id=e.course_id;

call GetAllstudents;
call getStudentsByDept(2s);