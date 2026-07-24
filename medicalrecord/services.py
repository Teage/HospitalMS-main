from extensions import db
from models.medicalrecord import Medicalrecord

def save_medical_record(data):
    medical_record = Medicalrecord(**data)

    db.session.add(medical_record)
    
    db.session.commit()
    return medical_record

def get_all_medical_record_service():
    medicalrecord = Medicalrecord.query.all()

    return medicalrecord # The calling code are the following: