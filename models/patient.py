from extensions import db


class Patient(db.Model):

    __tablename__ = "patients"

    id = db.Column(db.Integer, primary_key=True)
    patient_number = db.Column(db.String(50), unique=True)
    fname = db.Column(db.String(100), nullable=False)
    lname = db.Column(db.String(100), nullable=False)
    insurance_number = db.Column(db.String(50), nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    dob = db.Column(db.Date, nullable=False)
    blood_group = db.Column(db.String(5), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    emergency_contact = db.Column(db.String(20), nullable=False)
    address = db.Column(db.String(200), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    registered_at = db.Column(db.DateTime, default=db.func.current_timestamp())

def set_id(self, id):
    self.id = id

def get_id(self):
    return str(self.id)

def set_patient_number(self, patient_number):
    self.patient_number = patient_number

def get_patient_number(self):
    return self.patient_number

def set_fname(self, fname):
    self.fname = fname

def get_fname(self):
    return self.fname

def set_lname(self, lname):
    self.lname = lname

def get_lname(self):
    return self.lname

def set_age(self, age):
    self.age = age

def get_age(self):
    return self.age

def set_gender(self, gender):
    self.gender = gender

def get_gender(self):
    return self.gender

def set_dob(self, dob):
    self.dob = dob

def get_dob(self):
    return self.dob

def set_blood_group(self, blood_group):
    self.blood_group = blood_group

def get_blood_group(self):
    return self.blood_group

def set_email(self, email):
    self.email = email  

def get_email(self):
    return self.email

def set_emergency_contact(self, emergency_contact):
    self.emergency_contact = emergency_contact

def get_emergency_contact(self):
    return self.emergency_contact

def set_address(self, address):
    self.address = address

def get_address(self):
    return self.address

def set_phone(self, phone):
    self.phone = phone

def get_phone(self):
    return self.phone

def set_registered_at(self, registered_at):
    self.registered_at = registered_at

def get_registered_at(self):
    return self.registered_at

def __str__(self):
    return f"Patient: {self.fname} {self.lname}"

def __repr__(self):
    return f"<Patient {self.fname} {self.lname}>"
