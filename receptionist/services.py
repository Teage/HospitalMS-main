from extensions import db
from models.receptionist import Receptionist

def add_receptionist(data):
    receptionist = Receptionist(**data)

    db.session.add(receptionist)
    db.session.commit()
    return receptionist