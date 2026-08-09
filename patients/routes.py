from datetime import datetime

from flask import flash
from flask import request
from flask import Blueprint, redirect, render_template, url_for

from patients.services import register_patient_service,delete_patient_service

patients = Blueprint('patients', __name__)

@patients.route('/register_patient', methods=['GET', 'POST'])
def register_patient():
    if request.method == 'POST':
        #instead of recieving data with the request.form, we can use a dictionary to store the data and pass it to the service function
        data = {
        # "patient_number": request.form["patient_number"],
        "fname": request.form["fname"],
        "lname": request.form["lname"],
        "insurance_number": request.form["insurance_number"],
        "gender": request.form["gender"],
        "dob":datetime.strptime(request.form["dob"], "%Y-%m-%d").date(),
        "blood_group": request.form["blood_group"],
        "email": request.form["email"],
        "phone": request.form["phone"],
        "emergency_contact": request.form["emergency_contact"],
        "address": request.form["address"],
        # "registered_at": request.form["registered_at"],
        }

        register_patient_service(data)

        # Save the patient to the database
        
        flash("Patient registered successfully!", "success")
        # return redirect(url_for('dashboard.doctor'))
    return render_template('dashbaord/receptionist.html')

@patients.route('/register_patient_admin', methods=['GET', 'POST'])
def register_patient_admin():
    if request.method == 'POST':
        #instead of recieving data with the request.form, we can use a dictionary to store the data and pass it to the service function
        data = {
        # "patient_number": request.form["patient_number"],
        "fname": request.form["fname"],
        "lname": request.form["lname"],
        "insurance_number": request.form["insurance_number"],
        "gender": request.form["gender"],
        "dob":datetime.strptime(request.form["dob"], "%Y-%m-%d").date(),
        "blood_group": request.form["blood_group"],
        "email": request.form["email"],
        "phone": request.form["phone"],
        "emergency_contact": request.form["emergency_contact"],
        "address": request.form["address"],
        # "registered_at": request.form["registered_at"],
        }

        register_patient_service(data)

        # Save the patient to the database
        
        flash("Patient registered successfully!", "success")
        # return redirect(url_for('dashboard.doctor'))
        return redirect(url_for('dashboard.admin'))
    return render_template('dashboard/admin2.html')
     

@patients.route('/delete_patient/<int:id>')
def delete_patient(id): 
        success = delete_patient_service(id)
        if success:
            flash("Patient deleted successfully!", "success")
            
        else:
            flash("Failed to delete patient.", "error")
            # return redirect(url_for('dashboard.doctor'))
        return redirect(url_for('dashboard.doctor'))


