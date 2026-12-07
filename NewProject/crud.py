from sqlalchemy.orm import Session
import models
import schemas


def create_employee(db: Session, employee: schemas.EmployeeCreate):
    db_employee = models.Employee(**employee.model_dump(exclude_none=True))

    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)

    return db_employee


def get_employees(db: Session):
    return db.query(models.Employee).all()


def get_employee_by_id(db: Session, emp_id: int):
    return db.query(models.Employee).filter(
        models.Employee.EmployeeID == emp_id
    ).first()


def update_employee(db: Session, emp_id: int, employee: schemas.EmployeeCreate):
    db_employee = get_employee_by_id(db, emp_id)

    if db_employee:
        for field, value in employee.model_dump(exclude_unset=True).items():
            setattr(db_employee, field, value)

        db.commit()
        db.refresh(db_employee)

    return db_employee


def delete_employee(db: Session, emp_id: int):
    db_employee = get_employee_by_id(db, emp_id)

    if db_employee:
        db.delete(db_employee)
        db.commit()

    return db_employee