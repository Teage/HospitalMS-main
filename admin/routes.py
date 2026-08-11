from flask import Blueprint, redirect, render_template, request, url_for, url_for


from doctors.services import doctorService

admin = Blueprint('admin', __name__, template_folder='templates') #create blueprint

@admin.route('/add_doctor', methods=['GET', 'POST'])
def add_doctor():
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
        doctorService(data)
        return  redirect(url_for('dashboard.admin'))
    return render_template('addDoctor.html')