import sqlite3

from flask_login import login_required, login_user
from extensions import db
from flask import  redirect,  url_for
from __init__ import create_app
from models.appointment import Appointment


app = create_app()

with app.app_context():
        db.create_all() #This line is used to create all tables(models)
        print(db.engine.url)
        print(db.metadata.tables.keys())
        print('Database uri:',db.engine.url)
        print('database file:', db.engine.url.database)

#request.form

# login_user(user)


@app.route('/')
def auth_login():
    return redirect(url_for('auth.login'))

@app.route('/logout')
def logout_user():
    logout_user()
    return redirect(url_for('auth.logout'))


@app.route('/register', methods=['GET', 'POST'])
def reg_users():
    return redirect(url_for('auth.register_users'))


# import sqlite3

# connection = sqlite3.connect('instance/Hms.db')
# cursor = connection.cursor()
# cursor.execute("CREATE TABLE IF NOT EXISTS employees (id INTEGER PRIMARY KEY, employee_number TEXT(50) UNIQUE, firstname TEXT(100) NOT NULL, lastname TEXT(100) NOT NULL, gender TEXT(10) NOT NULL, email TEXT(120) UNIQUE NOT NULL, phone TEXT(20) NOT NULL, position TEXT(100) NOT NULL, status TEXT(20) NOT NULL DEFAULT 'active', dob DATE NOT NULL, address TEXT(200) NOT NULL, department_id INTEGER NOT NULL,registered_at DATETIME DEFAULT CURRENT_TIMESTAMP, FOREIGN KEY(department_id) REFERENCES departments(id))")

# connection.commit()
# connection.close()
# print("Table was created successfully")


# @app.route('/register_user', methods=['GET', 'POST'])
# def register_user():
#     return redirect(url_for('auth.register_users')) 

print(Appointment.__table__.columns.keys())

if __name__ == '__main__':
    app.run(debug=True)

