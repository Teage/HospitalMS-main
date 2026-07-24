from flask import Blueprint, redirect, request, url_for
from appointments.service import appointment_service
from extensions import db


appointment = Blueprint('appointments', __name__)


@appointment.route('/appointments', methods=['POST'])
def add_appointment():

    data = {
        'patient_id': request.form['patient_id'],
        'doctor_id': request.form['doctor_id'],
        'appointment_date': request.form['appointment_date'],
        
        }

    appointment = appointment_service(data)
    db.session.add(appointment)
    db.session.commit()

    return redirect(url_for('dashboard.admin'))
