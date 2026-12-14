from models.db import db
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(80), unique = False, nullable = False)
    last_name = db.Column(db.String(80),unique = False, nullable = False)
    direccion = db.Column(db.String(80),unique = False, nullable = True)
    celular = db.Column(db.String(80), unique =True, nullable = True)
    email = db.Column(db.String(120), unique = True, nullable = False)
    password_hash = db.Column(db.String(200), unique = False, nullable = False)
    

    def __init__(self, name, last_name, direccion, celular, email, password):
        self.name = name
        self.last_name = last_name
        self.direccion = direccion
        self.celular = celular
        self.email = email
        self.set_password(password)
        
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
        
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)    

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "last_name":self.last_name,
            "direccion":self.direccion,
            "celular":self.celular,
            "email": self.email,
        }

