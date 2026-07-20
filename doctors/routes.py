from flask import Blueprint, redirect, render_template, request, url_for

from doctors.services import doctorService


doctorrecord = Blueprint('doctorrecord', __name__)

@doctorrecord.route('/register_doctor', methods=['GET', 'POST'])
def save_doctor():
    if request.method == 'POST':


        data = {
            'firstname': request.form['firstname'],
            'lastname': request.form['lastname'],
            'gender': request.form['gender'],
            'email': request.form['email'],
            'phone':request.form['phone'],
            'address': request.form['address'],
            'specialization': request.form['specialization'],
            'licenseNumber': request.form['licenseNumber'],
        }
        
        # data = {
        #     'firstname': 'firstname',
        #     'lastname': 'lastname',
        #     'email': 'email',
        #     'address': 'address',
        #     'phone': 'phone',
        #     'specialization': 'specialization',
        #     'experience': 'experience',
        #     'licenseNumber': 'licenseNumber'
        # }

        data = doctorService(data)
        redirect(url_for('dashboard.admin'))
    return render_template('doctors/addDoctor.html', data=data)