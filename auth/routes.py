from flask_login import login_required, login_user, logout_user

from extensions import db
from werkzeug.security import check_password_hash, generate_password_hash
from flask import Blueprint, flash, redirect, render_template, request, url_for
from models.user import User

auth = Blueprint('auth', __name__,template_folder='templates')

@auth.route('/login', methods=['GET'])
def login():
     return render_template('login.html')

@auth.route('/validate_login', methods=['POST'])
def validate_login():
        # Handle form submission logic here
        username = request.form['username']
        password = request.form['password']

        # Check if the user exists in the database
        user = User.query.filter_by(username=username).first()
        if not user or not check_password_hash(user.password, password):
            # Invalid credentials, show an error message
            flash("Invalid username or password.", "error")
            return redirect(url_for('auth.login'))
        # User authenticated successfully, redirect to the admin page
        login_user(user, remember=True)
        role_routes = {
            'admin': 'dashboard.admin',
            'doctor': 'dashboard.doctor',
            'nurse': 'dashboard.nurse',
            'receptionist': 'dashboard.receptionist',
            'labtech': 'dashboard.labtech',
            'pharmacist': 'dashboard.pharmacist'
        }

        endpoint = role_routes.get(user.role)
        if endpoint:
            return redirect(url_for(endpoint))
        else:
            # Invalid credentials, show an error message
            flash("Invalid username or password.", "error")
            return redirect(url_for('auth.login'))
           

# @login_manager.user_loader
# def load_user(user_id):
#     return User.query.get(int(user_id))


#Logout route
@auth.route('/logout_user')
@login_required        
def logout():
    logout_user()
    return redirect(url_for('auth.login'))


#This route is for registering users. It handles both GET and POST requests.
#  When a POST request is made, it retrieves the form data, 
# checks if the passwords match, hashes the password, creates a new User object,
#  and saves it to the database. After successful registration, 
# it redirects to the login page. If the request is not a POST request, it renders the registration template.

@auth.route('/register_users', methods=['GET', 'POST'])
def register_users():
    if request.method == 'POST':

        # Handle form submission logic here
        username = request.form['username']
        password = request.form['password']
        confirm_password =  request.form['confirm_password']    
        email = request.form['email']
        role = request.form['role']
        
        # Check if passwords match
        if   password != confirm_password  :
                flash("Passwords do not match.", "error")
                return redirect(url_for('auth.register_users'))
        actual_password = generate_password_hash(password)
        # associate the form data with the User model and save it to the database
        user = User(username=username, email=email, password=actual_password, role=role, created_at=db.func.current_timestamp())
        db.session.add(user)
        db.session.commit()
        # Redirect to the login page after successful POST call
        return redirect(url_for('auth.login'))
    #Redirect to Get when POST request is not made
    return  render_template('register_user.html')
  

    # pass
