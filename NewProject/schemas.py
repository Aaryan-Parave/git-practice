from datetime import date
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


class EmployeeCreate(BaseModel):
    FirstName: str = Field(..., min_length=1, max_length=50)
    LastName: str = Field(..., min_length=1, max_length=50)
    Email: Optional[str] = Field(default=None, max_length=100)
    Salary: Optional[float] = Field(default=None, gt=0)
    HireDate: Optional[date] = None
    Gender: Optional[Literal["M", "F"]] = None
    DepartmentID: Optional[int] = None


class EmployeeResponse(EmployeeCreate):
    EmployeeID: int

    model_config = ConfigDict(from_attributes=True)