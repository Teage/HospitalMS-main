from extensions import db

class Doctor(db.Model):
     __tablename__ = "doctors"

     id = db.Column(db.Integer, primary_key=True)
     fname = db.Column(db.String(100), nullable=False)
     lname = db.Column(db.String(100), nullable=False)
     specialization = db.Column(db.String(100),nullable=False)
     department = db.Column(db.String(100),nullable=False)
     email = db.Column(db.String(120), unique=True, nullable=False)
     address = db.Column(db.String(200), nullable=False)
     phone = db.Column(db.String(20), nullable=False)
     license_number = db.Column(db.String(20),nullable=False)
     registered_at = db.Column(db.DateTime, default=db.func.current_timestamp())

     def __init__(self, fname, lname, specialization, department, email, address, phone):
         self.fname = fname
         self.lname = lname
         self.specialization = specialization
         self.department = department
         self.email = email
         self.address = address
         self.phone = phone