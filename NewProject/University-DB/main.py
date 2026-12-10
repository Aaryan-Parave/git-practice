from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

import crud
import model
import schemas
from database import Base, engine, get_db

# Creates any tables that do not already exist.
# Create the university_db database itself in MySQL/MariaDB first.
Base.metadata.create_all(bind=engine)

app = FastAPI(title="University Database API")


def run_write_operation(operation):
    """Convert database constraint errors into a readable HTTP 409 response."""
    try:
        return operation()
    except crud.DatabaseConflictError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc


@app.get("/")
def home():
    return {"message": "University Database API is running. Open /docs to test it."}


# -------------------- Department endpoints --------------------
@app.post("/departments", response_model=schemas.DepartmentResponse, status_code=status.HTTP_201_CREATED)
def create_department(department: schemas.DepartmentCreate, db: Session = Depends(get_db)):
    return run_write_operation(lambda: crud.create_department(db, department))


@app.get("/departments", response_model=list[schemas.DepartmentResponse])
def get_departments(db: Session = Depends(get_db)):
    return crud.get_departments(db)


@app.get("/departments/{department_id}", response_model=schemas.DepartmentResponse)
def get_department(department_id: int, db: Session = Depends(get_db)):
    department = crud.get_department_by_id(db, department_id)
    if department is None:
        raise HTTPException(status_code=404, detail="Department not found")
    return department


@app.put("/departments/{department_id}", response_model=schemas.DepartmentResponse)
def update_department(department_id: int, department: schemas.DepartmentCreate, db: Session = Depends(get_db)):
    updated = run_write_operation(lambda: crud.update_department(db, department_id, department))
    if updated is None:
        raise HTTPException(status_code=404, detail="Department not found")
    return updated


@app.delete("/departments/{department_id}", response_model=schemas.DepartmentResponse)
def delete_department(department_id: int, db: Session = Depends(get_db)):
    deleted = run_write_operation(lambda: crud.delete_department(db, department_id))
    if deleted is None:
        raise HTTPException(status_code=404, detail="Department not found")
    return deleted


# -------------------- Student endpoints --------------------
@app.post("/students", response_model=schemas.StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    return run_write_operation(lambda: crud.create_student(db, student))


@app.get("/students", response_model=list[schemas.StudentResponse])
def get_students(db: Session = Depends(get_db)):
    return crud.get_students(db)


@app.get("/students/{student_id}", response_model=schemas.StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = crud.get_student_by_id(db, student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@app.put("/students/{student_id}", response_model=schemas.StudentResponse)
def update_student(student_id: int, student: schemas.StudentCreate, db: Session = Depends(get_db)):
    updated = run_write_operation(lambda: crud.update_student(db, student_id, student))
    if updated is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return updated


@app.delete("/students/{student_id}", response_model=schemas.StudentResponse)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    deleted = run_write_operation(lambda: crud.delete_student(db, student_id))
    if deleted is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return deleted


# -------------------- Course endpoints --------------------
@app.post("/courses", response_model=schemas.CourseResponse, status_code=status.HTTP_201_CREATED)
def create_course(course: schemas.CourseCreate, db: Session = Depends(get_db)):
    return run_write_operation(lambda: crud.create_course(db, course))


@app.get("/courses", response_model=list[schemas.CourseResponse])
def get_courses(db: Session = Depends(get_db)):
    return crud.get_courses(db)


@app.get("/courses/{course_id}", response_model=schemas.CourseResponse)
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = crud.get_course_by_id(db, course_id)
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return course


@app.put("/courses/{course_id}", response_model=schemas.CourseResponse)
def update_course(course_id: int, course: schemas.CourseCreate, db: Session = Depends(get_db)):
    updated = run_write_operation(lambda: crud.update_course(db, course_id, course))
    if updated is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return updated


@app.delete("/courses/{course_id}", response_model=schemas.CourseResponse)
def delete_course(course_id: int, db: Session = Depends(get_db)):
    deleted = run_write_operation(lambda: crud.delete_course(db, course_id))
    if deleted is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return deleted


# -------------------- Enrollment endpoints --------------------
@app.post("/enrollments", response_model=schemas.EnrollmentResponse, status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    return run_write_operation(lambda: crud.create_enrollment(db, enrollment))


@app.get("/enrollments", response_model=list[schemas.EnrollmentResponse])
def get_enrollments(db: Session = Depends(get_db)):
    return crud.get_enrollments(db)


@app.get("/enrollments/{enrollment_id}", response_model=schemas.EnrollmentResponse)
def get_enrollment(enrollment_id: int, db: Session = Depends(get_db)):
    enrollment = crud.get_enrollment_by_id(db, enrollment_id)
    if enrollment is None:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return enrollment


@app.put("/enrollments/{enrollment_id}", response_model=schemas.EnrollmentResponse)
def update_enrollment(enrollment_id: int, enrollment: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    updated = run_write_operation(lambda: crud.update_enrollment(db, enrollment_id, enrollment))
    if updated is None:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return updated


@app.delete("/enrollments/{enrollment_id}", response_model=schemas.EnrollmentResponse)
def delete_enrollment(enrollment_id: int, db: Session = Depends(get_db)):
    deleted = run_write_operation(lambda: crud.delete_enrollment(db, enrollment_id))
    if deleted is None:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return deleted
