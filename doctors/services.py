from extensions import db
from models import Doctor

def doctorService(data):
     doctor = Doctor(**data)

     db.session.add(doctor)

     db.session.flush()

     doctor.patient_number = f"DOC-{doctor.id:06d}"

     db.session.commit()
     return doctor