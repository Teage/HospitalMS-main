
from datetime import datetime

from flask import Blueprint, redirect, request, url_for

from prescription.services import prescription_service

#initilize a Blueprint object
prescription = Blueprint('prescription', __name__)

@prescription.route('/save_prescription', methods=['POST'])
def save_prescription():

    data = {
        'patient_id': request.form['patient_id'],
        'doctor_id': request.form['doctor_id'],
        'medicine_name': request.form['medicine_name'],
        'dosage': request.form['dosage'],
        'frequency': request.form['frequency'],
        'duration': request.form['duration'],
        'instructions': request.form['instructions'],
        'prescription_date': datetime.strptime(request.form["prescription_date"], "%Y-%m-%d").date(),
        }
    
    prescription_service(data)
    return redirect(url_for('dashboard.doctor'))