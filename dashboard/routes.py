from flask import Blueprint, render_template
from flask_login import login_required

from appointments.service import get_all_appointments_service
from doctors.services import get_all_doctors_service
from medicalrecord.services import get_all_medical_record_service
from models.user import User
from models.medicalrecord import Medicalrecord
from patients.services import get_all_patients_service
from prescription.services import get_all_prescription_record

dashboard = Blueprint('dashboard', __name__)

@dashboard.route('/admin')
@login_required
def admin():
    users = User.query.all()
    patients = get_all_patients_service()
    doctors = get_all_doctors_service()
    appointments = get_all_appointments_service()
    return render_template('dashbaord/admin2.html', users=users,patients=patients,doctors=doctors,appointments=appointments)

@dashboard.route('/doctor')
@login_required
def doctor():
    patients = get_all_patients_service() # Fetch all patients from the database
    medicalrecords = get_all_medical_record_service()
    prescriptions = get_all_prescription_record()
    appointments = get_all_appointments_service()
    return render_template('dashbaord/doctor.html', patients=patients, medicalrecords=medicalrecords,prescriptions=prescriptions, appointments=appointments)

@dashboard.route('/receptionist')
@login_required
def receptionist():
    patients = get_all_patients_service()  # Fetch all patients from the database
    return render_template('dashbaord/receptionist.html', patients=patients)
    

#Better step to follow for getting all patient record in doctor dashboard
# @dashboard.route("/doctor")
# @login_required
# def doctor():
#     return render_template(
#         "dashboard/doctor_dashboard.html",
#         patients=get_all_patients(),
#         appointments=get_today_appointments(),
#         prescriptions=get_recent_prescriptions(),
#         lab_results=get_pending_lab_results(),
#         total_patients=count_patients()
#     )