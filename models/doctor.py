from extensions import db

class Doctor(db.Model):
     __tablename__ = "doctors"

     id = db.Column(db.Integer, primary_key=True)
     doctor_number = db.Column(db.String(50), unique=True)
     specialization = db.Column(db.String(100),nullable=False)
     license_number = db.Column(db.String(20),nullable=False)
     department_id = db.Column(db.Integer,db.ForeignKey('departments.id'),nullable=False)
     department = db.relationship('Department',foreign_keys=[department_id],back_populates='doctors')
     # employee_id = db.Column(db.Integer,db.ForeignKey('employees.id'),nullable=False)
     # employee = db.relationship('Employee',foreign_keys=[employee_id],back_populates='doctor')
     registered_at = db.Column(db.DateTime, default=db.func.current_timestamp())

    