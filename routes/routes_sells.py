from flask import Blueprint, render_template
from models.db import db
from models.sell import Sell
from utils.decorators import admin_required
routes_sells = Blueprint ('routes_sells', __name__, url_prefix='/sells')

#Pequeño grafico de ventas
@routes_sells.route('/')
@admin_required
def get_sells_data():
    
    ventas= Sell.query.all()

    labels = [v.mes for v in ventas]
    data = [v.monto for v in ventas]

    return render_template('charts/charts.html', labels=labels, data=data)