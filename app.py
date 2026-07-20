import sqlite3

from flask_login import login_required, login_user
from extensions import db
from models import user
from models.user import User
from flask import Flask, redirect, render_template, request, url_for
from auth.routes import auth
from __init__ import create_app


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



# @app.route('/register_user', methods=['GET', 'POST'])
# def register_user():
#     return redirect(url_for('auth.register_users')) 


if __name__ == '__main__':
    app.run(debug=True)

