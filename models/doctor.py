from extensions import db

class Doctor(db.Model):
     __tablename__ = "doctors"

     id = db.Column(db.Integer, primary_key=True)
     doctor_number = db.Column(db.String(50), unique=True)
     firstname = db.Column(db.String(100), nullable=False)
     lastname = db.Column(db.String(100), nullable=False)
     gender = db.Column(db.String(10), nullable=False)
     email = db.Column(db.String(120), unique=True, nullable=False)
     phone = db.Column(db.String(20), nullable=False)
     specialization = db.Column(db.String(100),nullable=False)
     license_number = db.Column(db.String(20),nullable=False)
    #  department = db.Column(db.String(100),nullable=False)
     address = db.Column(db.String(200), nullable=False)
     registered_at = db.Column(db.DateTime, default=db.func.current_timestamp())

    