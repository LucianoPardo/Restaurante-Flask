from models.db import db
from werkzeug.security import generate_password_hash, check_password_hash

class Employee(db.Model):
    id =db.Column(db.Integer, primary_key=True)
    name= db.Column (db.String(80), nullable=False)
    surname= db.Column (db.String(80), nullable=False)
    password= db.Column (db.String(255), unique=True, nullable=False)
    email= db.Column (db.String(100), unique=True, nullable=False)
    role=db.Column (db.String(20), nullable=False)

    def __init__ (self, name, surname, email, password, role):
        self.name=name
        self.surname=surname
        self.email=email
        self.password=password
        self.role=role
       

    def serialize (self):
        return{
            'id': self.id,
            'name': self.name,
            'surname': self.surname,
            'email': self.email,
            'password': self.password,
            'role': self.role
        }
    
    def hash_password(self, password):
        self.password = generate_password_hash(password)
    
    def verify_password(self, password):
        return check_password_hash(self.password, password)
