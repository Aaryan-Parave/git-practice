from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

import model
import schemas


class DatabaseConflictError(Exception):
    """Raised when a database constraint is violated."""


def _commit(db: Session):
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise DatabaseConflictError(
            "Database constraint failed. Check that the ID is unused, unique "
            "values such as Email or DepartmentName are not repeated, and all "
            "referenced DepartmentID, StudentID and CourseID values exist."
        ) from exc


# -------------------- Department --------------------
def create_department(db: Session, department: schemas.DepartmentCreate):
    db_department = model.Department(**department.model_dump())
    db.add(db_department)
    _commit(db)
    db.refresh(db_department)
    return db_department


def get_departments(db: Session):
    return db.query(model.Department).all()


def get_department_by_id(db: Session, department_id: int):
    return db.query(model.Department).filter(
        model.Department.DepartmentID == department_id
    ).first()


def update_department(db: Session, department_id: int, department: schemas.DepartmentCreate):
    db_department = get_department_by_id(db, department_id)
    if db_department is None:
        return None

    db_department.DepartmentName = department.DepartmentName
    _commit(db)
    db.refresh(db_department)
    return db_department


def delete_department(db: Session, department_id: int):
    db_department = get_department_by_id(db, department_id)
    if db_department is None:
        return None

    deleted_data = {
        "DepartmentID": db_department.DepartmentID,
        "DepartmentName": db_department.DepartmentName,
    }
    db.delete(db_department)
    _commit(db)
    return deleted_data


# -------------------- Student --------------------
def create_student(db: Session, student: schemas.StudentCreate):
    db_student = model.Student(**student.model_dump())
    db.add(db_student)
    _commit(db)
    db.refresh(db_student)
    return db_student


def get_students(db: Session):
    return db.query(model.Student).all()


def get_student_by_id(db: Session, student_id: int):
    return db.query(model.Student).filter(
        model.Student.StudentID == student_id
    ).first()


def update_student(db: Session, student_id: int, student: schemas.StudentCreate):
    db_student = get_student_by_id(db, student_id)
    if db_student is None:
        return None

    db_student.FirstName = student.FirstName
    db_student.LastName = student.LastName
    db_student.Email = student.Email
    db_student.DepartmentID = student.DepartmentID
    _commit(db)
    db.refresh(db_student)
    return db_student


def delete_student(db: Session, student_id: int):
    db_student = get_student_by_id(db, student_id)
    if db_student is None:
        return None

    deleted_data = {
        "StudentID": db_student.StudentID,
        "FirstName": db_student.FirstName,
        "LastName": db_student.LastName,
        "Email": db_student.Email,
        "DepartmentID": db_student.DepartmentID,
    }
    db.delete(db_student)
    _commit(db)
    return deleted_data


# -------------------- Course --------------------
def create_course(db: Session, course: schemas.CourseCreate):
    db_course = model.Course(**course.model_dump())
    db.add(db_course)
    _commit(db)
    db.refresh(db_course)
    return db_course


def get_courses(db: Session):
    return db.query(model.Course).all()


def get_course_by_id(db: Session, course_id: int):
    return db.query(model.Course).filter(
        model.Course.CourseID == course_id
    ).first()


def update_course(db: Session, course_id: int, course: schemas.CourseCreate):
    db_course = get_course_by_id(db, course_id)
    if db_course is None:
        return None

    db_course.CourseName = course.CourseName
    db_course.Credits = course.Credits
    db_course.DepartmentID = course.DepartmentID
    _commit(db)
    db.refresh(db_course)
    return db_course


def delete_course(db: Session, course_id: int):
    db_course = get_course_by_id(db, course_id)
    if db_course is None:
        return None

    deleted_data = {
        "CourseID": db_course.CourseID,
        "CourseName": db_course.CourseName,
        "Credits": db_course.Credits,
        "DepartmentID": db_course.DepartmentID,
    }
    db.delete(db_course)
    _commit(db)
    return deleted_data


# -------------------- Enrollment --------------------
def create_enrollment(db: Session, enrollment: schemas.EnrollmentCreate):
    db_enrollment = model.Enrollment(**enrollment.model_dump())
    db.add(db_enrollment)
    _commit(db)
    db.refresh(db_enrollment)
    return db_enrollment


def get_enrollments(db: Session):
    return db.query(model.Enrollment).all()


def get_enrollment_by_id(db: Session, enrollment_id: int):
    return db.query(model.Enrollment).filter(
        model.Enrollment.EnrollmentID == enrollment_id
    ).first()


def update_enrollment(db: Session, enrollment_id: int, enrollment: schemas.EnrollmentCreate):
    db_enrollment = get_enrollment_by_id(db, enrollment_id)
    if db_enrollment is None:
        return None

    db_enrollment.StudentID = enrollment.StudentID
    db_enrollment.CourseID = enrollment.CourseID
    db_enrollment.Semester = enrollment.Semester
    db_enrollment.Grade = enrollment.Grade
    _commit(db)
    db.refresh(db_enrollment)
    return db_enrollment


def delete_enrollment(db: Session, enrollment_id: int):
    db_enrollment = get_enrollment_by_id(db, enrollment_id)
    if db_enrollment is None:
        return None

    deleted_data = {
        "EnrollmentID": db_enrollment.EnrollmentID,
        "StudentID": db_enrollment.StudentID,
        "CourseID": db_enrollment.CourseID,
        "Semester": db_enrollment.Semester,
        "Grade": db_enrollment.Grade,
    }
    db.delete(db_enrollment)
    _commit(db)
    return deleted_data
