from extensions import db
from models.medicalrecord import Medicalrecord

def save_medical_record(data):
    medical_record = Medicalrecord(**data)

    db.session.add(medical_record)
    
    db.session.commit()
    return medical_record