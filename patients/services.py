from datetime import datetime
from random import random

from extensions import db
from models.patient import Patient


# def generate_patient_number():
#     last_patient = Patient.query.order_by(Patient.id.desc()).first()
#     if last_patient and last_patient.patient_number:
#         last_number = int(last_patient.patient_number.replace("PAT", ""))
#         new_number = last_number + 1
#     else:
#         new_number = 1

#     return f"PAT-{new_number:04d}"


def register_patient_service(data):

    patient = Patient(**data) #This creates a new Patient instance using the data dictionary passed to the function. The **data syntax unpacks the dictionary and passes its key-value pairs as keyword arguments to the Patient constructor.

    db.session.add(patient) # This will stage the new patient instance for insertion into the database. It doesn't actually write to the database yet; it just adds the patient to the current session.

    db.session.flush()  # This sends it to the database and generates the patient auto-generated ID

    patient.patient_number = f"PAT-{patient.id:06d}" # Generate patient number

    db.session.commit() # This commits the transaction, which means it writes all staged changes (including the new patient) to the database. After this line, the new patient is officially saved in the database.

    return patient

def get_all_patients_service():
    patients = Patient.query.all()  # Fetch all patients from the database
    return patients

def delete_patient_service(id):
    patient = db.session.get(Patient, id)
    if patient:
        db.session.delete(patient)
        db.session.commit()
        return True
    return False