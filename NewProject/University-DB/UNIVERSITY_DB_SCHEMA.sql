CREATE DATABASE IF NOT EXISTS university_db;
USE university_db;

-- The FastAPI application creates these tables from model.py.
-- This file is provided as a visual reference for the table relationships.

CREATE TABLE IF NOT EXISTS departments (
    DepartmentID INT NOT NULL,
    DepartmentName VARCHAR(100) NOT NULL UNIQUE,
    PRIMARY KEY (DepartmentID)
);

CREATE TABLE IF NOT EXISTS students (
    StudentID INT NOT NULL,
    FirstName VARCHAR(50) NOT NULL,
    LastName VARCHAR(50) NOT NULL,
    Email VARCHAR(120) NOT NULL UNIQUE,
    DepartmentID INT NOT NULL,
    PRIMARY KEY (StudentID),
    FOREIGN KEY (DepartmentID) REFERENCES departments(DepartmentID)
);

CREATE TABLE IF NOT EXISTS courses (
    CourseID INT NOT NULL,
    CourseName VARCHAR(100) NOT NULL,
    Credits INT NOT NULL,
    DepartmentID INT NOT NULL,
    PRIMARY KEY (CourseID),
    FOREIGN KEY (DepartmentID) REFERENCES departments(DepartmentID)
);

CREATE TABLE IF NOT EXISTS enrollments (
    EnrollmentID INT NOT NULL,
    StudentID INT NOT NULL,
    CourseID INT NOT NULL,
    Semester VARCHAR(30) NOT NULL,
    Grade VARCHAR(5) NULL,
    PRIMARY KEY (EnrollmentID),
    FOREIGN KEY (StudentID) REFERENCES students(StudentID),
    FOREIGN KEY (CourseID) REFERENCES courses(CourseID)
);
