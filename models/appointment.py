from extensions import db

class Appointment(db.Model):

    __tablename__ = "appointment"

    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    appointment_number = db.Column(db.String(20), unique=True, nullable=True)
    appointment_date = db.Column(db.Date, nullable=False)
    appointment_time = db.Column(db.Time, nullable=False)
    visit_purpose = db.Column(db.String(255), nullable=False)
    status = db.Column(db.String(50), nullable=False, default='Scheduled')
    priority = db.Column(db.String(50), nullable=False, default='Normal')
    patient = db.relationship('Patient',backref='appointments' )
    doctor = db.relationship('Doctor',backref='appointments')
    # notes = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())
    updated_at = db.Column(db.DateTime, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())
    