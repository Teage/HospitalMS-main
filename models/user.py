from extensions import db
from flask_login import UserMixin

class User(UserMixin, db.Model):
    __tablename__ = "users"

    # Define the columns for the users table and declare the fields for the User model.

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    # confirm_password = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=db.func.current_timestamp())    
    


    def get_id(self):
        return str(self.id)
    def set_id(self, id):
        self.id = id

    def get_password(self):
        return self.password
    def set_password(self, password):
        self.password = password


    def get_email(self):
        return self.email
    def set_email(self, email):
        self.email = email
    
    def get_username(self):
        return self.username
    def set_username(self, username):
        self.username = username
    
    def get_role(self):
        return self.role
    def set_role(self, role):
        self.role = role
    def set_created_at(self, created_at):
        self.created_at = created_at
    def get_created_at(self):
        return self.created_at
    
    # phone_number = db.Column(db.String(20), nullable=True)
    # address = db.Column(db.String(255), nullable=True)
    # date_of_birth = db.Column(db.Date, nullable=True)
    # gender = db.Column(db.String(10), nullable=True)
    # blood_group = db.Column(db.String(5), nullable=True)
    def __str__(self):
        return f"User: {self.username}" 

    def __repr__(self):
        return f"<User {self.username}>"