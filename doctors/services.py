from extensions import db
from models.doctor import Doctor

def doctorService(data):
     doctor = Doctor(**data)

     db.session.add(doctor)

     db.session.flush()

     doctor.doctor_number = f"DOC-{doctor.id:06d}"

     db.session.commit()
     return doctor

def get_all_doctors_service():
    doctors = Doctor.query.all()
    return doctors