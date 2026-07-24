from datetime import datetime

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user

from models.patient import Patient

medicalrecord = Blueprint('medicalrecord', __name__)
from medicalrecord.services import  save_medical_record   


@medicalrecord.route('/add_medical_record', methods=['POST', 'GET'])
def add_medical_record():
 if request.method == 'POST':
    data = {
        'patient_id': request.form['patient_id'],
        'doctor_id': request.form['doctor_id'], #
        # 'patient_number': Patient.patient_number,
        # 'medical_record_date': request.json['medical_record_date'],
        'blood_Pressure': request.form['blood_pressure'],
        'heart_rate': request.form['heart_rate'],
        'temperature': request.form['temperature'],
        'weight': request.form['weight'],
        'symptoms': request.form['symptoms'],
        'diagnosis': request.form['diagnosis'],
        'medical_note': request.form['medical_notes'],
        "visit_date":datetime.strptime(request.form["visit_date"], "%Y-%m-%d").date(),
        'treatment_plan': request.form['treatment_plan'],
    
    }

    save_medical_record(data)
    
    # patient_number = Patient.query.filter_by(patient_number=request.form["patient_number"]).first()

    # if not patient_number:
    #     flash("Patient number not found.", "error")
    flash("Medical Record added successfully!", "success")
    return redirect(url_for("dashboard.doctor"))
 return redirect(url_for("dashboard.doctor"))
