from datetime import datetime

from flask import Blueprint, redirect, render_template, request, url_for, url_for


from admin.services import department_service, employee_service, get_all_departments_service
from doctors.services import doctorService

admin = Blueprint('admin', __name__) #create blueprint

@admin.route('/add_doctor', methods=['GET', 'POST'])
def add_doctor():
    if request.method == 'POST':
        data = {
            # 'firstname': request.form['firstname'],
            # 'lastname': request.form['lastname'],
            # 'gender': request.form['gender'],
            # 'email': request.form['email'],
            # 'phone':request.form['phone'],
            # 'address': request.form['address'],
            'specialization': request.form['specialization'],
            'license_number': request.form['license_number'],
        }
        doctorService(data)
        return  redirect(url_for('dashboard.admin'))
    return render_template('addDoctor.html')


@admin.route('/add_department_form', methods=['GET', 'POST'])
def add_department_form():
    if request.method == 'POST':
        data = {
            'department_name': request.form['department_name'],
            'description': request.form['description'],
            'head_of_department': request.form['head_of_department'],
            # 'department_id': request.form['department_id'],  
        }
        from admin.services import department_service
        department_service(data)
        return redirect(url_for('dashboard.admin'))
    return render_template('department/create_department.html')

@admin.route('/add_employee', methods=['GET', 'POST'])
def add_employee():
    departments = get_all_departments_service()  # Fetch all departments from the database
    if request.method == 'POST':
        data = {
            'firstname': request.form['firstname'],
            'lastname': request.form['lastname'],
            'gender': request.form['gender'],
            'email': request.form['email'],
            'phone':request.form['phone'],
            'dob': datetime.strptime(request.form['dob'], '%Y-%m-%d').date(),
            'address': request.form['address'],
            'position': request.form['position'],
            'department_id':int(request.form['department_id']),
            'status': request.form['status'],
            'joining_date': datetime.strptime(request.form['joining_date'], '%Y-%m-%d').date(),
        }
        employee_service(data)
        return redirect(url_for('dashboard.admin'))
    
    return render_template('employee/addEmployee.html', departments=departments)