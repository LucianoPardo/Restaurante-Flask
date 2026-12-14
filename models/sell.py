from models.db import db

class Sell(db.Model):
    id= db.Column(db.Integer, primary_key=True)
    mes = db.Column(db.String(25), nullable=False)
    monto = db.Column(db.Float)

    def __init__(self, mes, monto):
        self.mes = mes
        self.monto = monto

    def serialize(self):
        return {
            'id': self.id,
            'mes': self.mes,
            'monto': self.monto
        }
    
    