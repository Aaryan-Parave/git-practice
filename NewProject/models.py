from sqlalchemy import Column, Date, Integer, Numeric, String, text
from database import Base


class Employee(Base):
    __tablename__ = "employees"

    EmployeeID = Column(Integer, primary_key=True, autoincrement=True)
    FirstName = Column(String(50), nullable=False)
    LastName = Column(String(50), nullable=False)
    Email = Column(String(100), unique=True, nullable=True)
    Salary = Column(Numeric(10, 2), nullable=True)
    HireDate = Column(Date, server_default=text("(curdate())"), nullable=True)
    Gender = Column(String(1), nullable=True)
    DepartmentID = Column(Integer, nullable=True)