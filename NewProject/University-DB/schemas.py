from typing import Optional

from pydantic import BaseModel, ConfigDict


class DepartmentCreate(BaseModel):
    DepartmentID: int
    DepartmentName: str


class DepartmentResponse(DepartmentCreate):
    model_config = ConfigDict(from_attributes=True)


class StudentCreate(BaseModel):
    StudentID: int
    FirstName: str
    LastName: str
    Email: str
    DepartmentID: int


class StudentResponse(StudentCreate):
    model_config = ConfigDict(from_attributes=True)


class CourseCreate(BaseModel):
    CourseID: int
    CourseName: str
    Credits: int
    DepartmentID: int


class CourseResponse(CourseCreate):
    model_config = ConfigDict(from_attributes=True)


class EnrollmentCreate(BaseModel):
    EnrollmentID: int
    StudentID: int
    CourseID: int
    Semester: str
    Grade: Optional[str] = None


class EnrollmentResponse(EnrollmentCreate):
    model_config = ConfigDict(from_attributes=True)
