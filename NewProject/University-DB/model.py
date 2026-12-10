from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from database import Base


class Department(Base):
    __tablename__ = "departments"

    # IDs are supplied manually; the database will not generate them.
    DepartmentID = Column(Integer, primary_key=True, autoincrement=False)
    DepartmentName = Column(String(100), unique=True, nullable=False)

    students = relationship("Student", back_populates="department")
    courses = relationship("Course", back_populates="department")


class Student(Base):
    __tablename__ = "students"

    StudentID = Column(Integer, primary_key=True, autoincrement=False)
    FirstName = Column(String(50), nullable=False)
    LastName = Column(String(50), nullable=False)
    Email = Column(String(120), unique=True, nullable=False)
    DepartmentID = Column(
        Integer,
        ForeignKey("departments.DepartmentID"),
        nullable=False,
    )

    department = relationship("Department", back_populates="students")
    enrollments = relationship("Enrollment", back_populates="student")


class Course(Base):
    __tablename__ = "courses"

    CourseID = Column(Integer, primary_key=True, autoincrement=False)
    CourseName = Column(String(100), nullable=False)
    Credits = Column(Integer, nullable=False)
    DepartmentID = Column(
        Integer,
        ForeignKey("departments.DepartmentID"),
        nullable=False,
    )

    department = relationship("Department", back_populates="courses")
    enrollments = relationship("Enrollment", back_populates="course")


class Enrollment(Base):
    __tablename__ = "enrollments"

    EnrollmentID = Column(Integer, primary_key=True, autoincrement=False)
    StudentID = Column(
        Integer,
        ForeignKey("students.StudentID"),
        nullable=False,
    )
    CourseID = Column(
        Integer,
        ForeignKey("courses.CourseID"),
        nullable=False,
    )
    Semester = Column(String(30), nullable=False)
    Grade = Column(String(5), nullable=True)

    student = relationship("Student", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")
