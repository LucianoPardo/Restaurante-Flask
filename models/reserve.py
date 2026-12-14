from models.db import db
from datetime import date

class Reserve(db.Model):
    id_reserve = db.Column(db.Integer, primary_key = True)
    fecha = db.Column(db.Date, nullable = False, default = date.today)
    numero_personas = db.Column(db.Integer, nullable = False)
    comentario = db.Column(db.String(100))
    
    
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    user = db.relationship('User', backref='reservas')

    def __init__(self, fecha, numero_personas, comentario, user_id):
        self.fecha = fecha
        self.numero_personas = numero_personas
        self.comentario = comentario
        self.user_id = user_id

    def serialize(self):
        return {
            "id_reserve": self.id_reserve,
            "fecha": self.fecha,
            "numero_personas":self.numero_personas,
            "comentario":self.comentario,
        }

