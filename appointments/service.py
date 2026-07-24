from extensions import db
from models.appointment import Appointment


def appointment_service(data):
    appointment = Appointment(**data)

    db.session.add(appointment)
    db.session.commit()
    return appointment


    