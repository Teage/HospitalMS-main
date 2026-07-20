
from flask import Blueprint, flash, render_template, request

from receptionist.services import add_receptionist


receptionist = Blueprint('receptionist', __name__)


@receptionist.route('/register_receptionist', methods=['GET', 'POST'])
def receptionist_page():
    if request.method == 'POST':
        data ={
            'fname': 'fname',
            'lname': 'lname',
            'email': 'email',
            'address': 'address',
            'phone': 'phone',
        }

        add_receptionist(data)
        flash("Receptionist registered successfully!", "success")
    return render_template('receptionist/receptionist.html', data=data)