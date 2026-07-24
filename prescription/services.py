from flask import redirect, url_for

from models.prescription import Prescription
from extensions import db

def prescription_service(data):
    prescription = Prescription(**data)

    db.session.add(prescription)
    db.session.commit()
    
    return prescription

def get_all_prescription_record():
    prescriptions = Prescription.query.all()
    return prescriptions
   
