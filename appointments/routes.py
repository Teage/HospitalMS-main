from datetime import datetime

from flask import Blueprint, redirect, render_template, request, url_for
from appointments.service import appointment_service
from extensions import db


appointments = Blueprint('appointments', __name__)


@appointments.route('/add_appointments', methods=['GET','POST'])
def add_appointment():
        if request.method == 'POST':
            data = {
                'patient_id': request.form['patient_id'],
                'doctor_id': request.form['doctor_id'],
                 'appointment_date': datetime.strptime(request.form['appointment_date'],"%Y-%m-%d").date(),
                 'appointment_time': datetime.strptime(request.form['appointment_time'], "%H:%M").time(),
                'visit_purpose': request.form['visit_purpose'],
                'status': request.form['status'],
                'priority': request.form['priority']
                }
            # datetime.strptime(request.form["dob"], "%Y-%m-%d").date(),

            appointment_service(data)
            # db.session.add(appointment) session already commit appoint object in service function
            db.session.commit()
            return redirect(url_for('dashboard.receptionist'))
        return render_template('appointment/add_appointment.html')


@appointments.route('/get_appointment_form', methods=['GET'])
def get_appointment_form():
    return render_template('appointment/appointment.html')
