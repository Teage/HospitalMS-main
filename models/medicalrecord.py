from extensions import db
from models.doctor import Doctor

class Medicalrecord(db.Model):
    __tablename__ = "medicalrecords"
    id = db.Column(db.Integer, primary_key=True)
    # patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    patient_number = db.Column(db.String(50), nullable=False)
    # doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    medical_record_date = db.Column(db.Date, nullable=False)
    blood_Pressure = db.Column(db.String(255), nullable=False)
    heart_rate = db.Column(db.String(255), nullable=False)
    temperature = db.Column(db.String(255), nullable=False)
    weight = db.Column(db.String(255), nullable=False)
    symptoms = db.Column(db.String(255), nullable=False)
    diagnosis = db.Column(db.String(255), nullable=False)
    treatment_plan = db.Column(db.String(255), nullable=False)
    medical_note = db.Column(db.String(255), nullable=False)
    visit_date = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    updated_at = db.Column(db.DateTime, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())

   
