from flask import Blueprint, render_template
from flask_login import login_required

from patients.services import get_all_patients_service

dashboard = Blueprint('dashboard', __name__)

@dashboard.route('/admin')
@login_required
def admin():
    return render_template('dashbaord/admin2.html')

@dashboard.route('/doctor')
@login_required
def doctor():
    patients = get_all_patients_service()  # Fetch all patients from the database
    return render_template('dashbaord/doctor.html', patients=patients)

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