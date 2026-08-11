from extensions import db
from models.appointment import Appointment


def appointment_service(data):
    
    appointment = Appointment(**data)

    db.session.add(appointment)

    db.session.flush()  # Flush to get the generated ID

    # Generate a unique appointment number
    appointment.appointment_number = f"APPT-{appointment.id:06d}"

    db.session.commit()

    return appointment

def get_all_appointments_service():
    appointments =Appointment.query.all()
    return appointments