from extensions import db


class Prescription(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    medicine_name = db.Column(db.String(255), nullable=False)
    dosage = db.Column(db.String(255), nullable=False)
    frequency = db.Column(db.String(255), nullable=False)
    duration = db.Column(db.String(255), nullable=False)
    instructions = db.Column(db.String(255), nullable=False)
    prescription_date = db.Column(db.Date, nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())

    def __init__(self, patient_id, doctor_id, medicine_name, dosage, frequency, duration, instructions, prescription_date):
        self.patient_id = patient_id
        self.doctor_id = doctor_id
        self.medicine_name = medicine_name
        self.dosage = dosage
        self.frequency = frequency
        self.duration = duration
        self.instructions = instructions
        self.prescription_date = prescription_date