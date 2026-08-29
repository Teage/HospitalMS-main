from extensions import db
from models.employee import Employee

from models.department import Department


def department_service(data):
    department = Department(**data)
    db.session.add(department)

    db.session.flush()  # Flush to get the generated ID

    department.department_number = f"DEPT-{department.id:04d}"  # Generate department number

    db.session.commit() 
    return department

def get_all_departments_service():
    departments = Department.query.all()
    return departments

def employee_service(data):
   

    employee = Employee(**data)
    db.session.add(employee)

    db.session.flush()  # Flush to get the generated ID

    employee.employee_number = f"EMP-{employee.id:04d}"  # Generate employee number

    db.session.commit() 
    return employee

def get_all_employee_service():
    employees = Employee.query.all()
    return employees