from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
import models
import schemas
import crud
from database import engine, SessionLocal


app = FastAPI()
models.Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def _commit_error_detail(exc: IntegrityError) -> str:
    msg = str(exc.orig) if exc.orig else str(exc)
    if "Duplicate entry" in msg:
        return "Employee with this email already exists"
    if "FK_Department" in msg:
        return "Referenced department does not exist"
    if "employee_project" in msg:
        return "Cannot delete employee assigned to existing projects"
    return "Database integrity constraint violated"


@app.post("/employees/", response_model=schemas.EmployeeResponse)
@app.post("/empoyees/", response_model=schemas.EmployeeResponse, include_in_schema=False)
def create_employee(employee: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_employee(db, employee)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail=_commit_error_detail(exc)) from exc


@app.get("/employees/", response_model=list[schemas.EmployeeResponse])
def get_employees(db: Session = Depends(get_db)):
    return crud.get_employees(db)


@app.get("/employees/{emp_id}", response_model=schemas.EmployeeResponse)
def get_employee(emp_id: int, db: Session = Depends(get_db)):
    employee = crud.get_employee_by_id(db, emp_id)

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


@app.put("/employees/{emp_id}", response_model=schemas.EmployeeResponse)
def update_employee(
    emp_id: int,
    employee: schemas.EmployeeCreate,
    db: Session = Depends(get_db)
):
    try:
        updated_employee = crud.update_employee(
            db,
            emp_id,
            employee
        )
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail=_commit_error_detail(exc)) from exc

    if not updated_employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return updated_employee


@app.delete("/employees/{emp_id}", response_model=schemas.EmployeeResponse)
@app.delete("/employee/{emp_id}", response_model=schemas.EmployeeResponse, include_in_schema=False)
def delete_employee(emp_id: int, db: Session = Depends(get_db)):
    try:
        employee = crud.delete_employee(db, emp_id)
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail=_commit_error_detail(exc)) from exc

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee