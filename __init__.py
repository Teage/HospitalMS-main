from flask import Flask, app
from extensions import db, login_manager, bcrypt
from auth.routes import auth
from appointments.routes import appointments
from models.user import User
from dashboard.routes import admin, dashboard
from patients.routes import patients
from medicalrecord.routes import medicalrecord
# from doctors.routes import doctorrecord
from prescription.routes import prescription
from admin.routes import admin

def create_app():
    app = Flask(__name__)

    

    app.secret_key = "Master_"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///Hms.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)

    # Register blueprints for authentication 
    app.register_blueprint(auth)

    app.register_blueprint(patients, url_prefix='/patients')
    #Register blueprints for other modules (e.g., dashboard, admin, etc.) if needed
    app.register_blueprint(dashboard)

    app.register_blueprint(medicalrecord)

    # app.register_blueprint(doctorrecord)
    app.register_blueprint(prescription)
    app.register_blueprint(appointments)
    app.register_blueprint(admin, url_prefix='/admin')
   

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))
    login_manager.login_view = "auth.login"


    return app
