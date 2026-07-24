from flask import Blueprint, redirect, render_template, request, url_for

from doctors.services import doctorService


doctorrecord = Blueprint('doctorrecord', __name__,template_folder='templates') #create blueprint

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
            'license_number': request.form['license_number'],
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

        doctorService(data)
        return  redirect(url_for('dashboard.admin'))
    return render_template('addDoctor.html')