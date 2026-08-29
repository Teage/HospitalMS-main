from extensions import db

class Department(db.Model):
    __tablename__ = 'departments'

    id = db.Column(db.Integer, primary_key=True)
    department_number = db.Column(db.String(20), unique=True, nullable=False)
    department_name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.String(255), nullable=False)
    head_of_department = db.Column(db.Integer,db.ForeignKey('employees.id'), nullable=True, comment="Foreign key referencing the Employee table for the head of the department",unique=True)
       # The particular employee who is the department head
    head_employee = db.relationship('Employee',foreign_keys=[head_of_department],lazy=True)
    doctors = db.relationship('Doctor',foreign_keys='Doctor.department_id', back_populates='department', lazy=True)
    # The list of doctors and employees associated with this department
    employees = db.relationship('Employee',foreign_keys='Employee.department_id',back_populates='department')
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())