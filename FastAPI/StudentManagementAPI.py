from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class Student(BaseModel):
    roll_no: int
    name: str
    std: str
    marks: float


students: list[Student] = []


# CREATE - Add a new student
@app.post("/students")
def create_student(student: Student):
    for s in students:
        if s.roll_no == student.roll_no:
            raise HTTPException(status_code=400, detail="Roll number already exists")
    students.append(student)
    return {"message": "Student added", "student": student}


# READ ALL - Get all students
@app.get("/students")
def get_all_students():
    return students


# READ ONE - Get a student by roll_no
@app.get("/students/{roll_no}")
def get_student(roll_no: int):
    for s in students:
        if s.roll_no == roll_no:
            return s
    raise HTTPException(status_code=404, detail="Student not found")


# UPDATE - Update an existing student by roll_no
@app.put("/students/{roll_no}")
def update_student(roll_no: int, updated_student: Student):
    for i, s in enumerate(students):
        if s.roll_no == roll_no:
            students[i] = updated_student
            return {"message": "Student updated", "student": updated_student}
    raise HTTPException(status_code=404, detail="Student not found")


# DELETE - Remove a student by roll_no
@app.delete("/students/{roll_no}")
def delete_student(roll_no: int):
    for i, s in enumerate(students):
        if s.roll_no == roll_no:
            removed = students.pop(i)
            return {"message": "Student deleted", "student": removed}
    raise HTTPException(status_code=404, detail="Student not found")