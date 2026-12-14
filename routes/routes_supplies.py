from flask import Blueprint, render_template, redirect, flash, url_for, request
from models.db import db
from models.supplies import Supply
from utils.decorators import admin_required

available_categories = ['Bebidas', 'Frutas','Verduras', 'Lácteos', 'Carnes', 'Huevos', 'Utensilios', 'Limpieza', 'Otros']


routes_supplies = Blueprint ('routes_supplies', __name__, url_prefix='/supplies')

#Mostrar insumos y filtrado de categoria
@routes_supplies.route('/') 
@admin_required
def get_supplies():
    category = request.args.get('category')

    if category and category != "Todos":
        supplies = Supply.query.filter_by(category=category).all()
    else:
        supplies = Supply.query.all()

    return render_template(
        'supplies/get_supplies.html',
        supplies=supplies,
        categories=available_categories,
        category_selected=category
    )

#Crear nuevo insumo
@routes_supplies.route('/create', methods=['GET', 'POST'])
@admin_required
def create_supply():
    if request.method == 'POST':
        name = request.form['name']
        category = request.form['category']
        quantity = request.form['quantity']
        price = request.form['price']

        try:
            quantity = int(quantity)
            price = float(price)
        except ValueError:
            flash("Los valores de cantidad y precio deben ser numéricos.", "error")
            return redirect(url_for('routes_supplies.create_supply'))

        if quantity < 0 or price < 0:
            flash("La cantidad y el precio deben ser mayores o iguales a 0.", "error")
            return redirect(url_for('routes_supplies.create_supply'))

        existing_supply = Supply.query.filter((Supply.name == name)).first()
        if existing_supply:
            flash("Ya existe un insumo con ese nombre.", "error")
            return redirect(url_for('routes_supplies.create_supply'))

        new_supply = Supply(name=name, category=category, quantity=quantity, price=price)
        db.session.add(new_supply)
        db.session.commit()
        flash("Insumo añadido.", "success")
        return redirect(url_for('routes_supplies.get_supplies'))
    return render_template('supplies/create_supplies.html', categories=available_categories)


#Eliminar insumo
@routes_supplies.route('/delete/<int:supply_id>', methods=['POST'])
@admin_required
def delete_supply(supply_id):
    supply = Supply.query.get(supply_id)
    if supply:
        db.session.delete(supply)
        db.session.commit()
        flash("Insumo eliminado.", "success")
    else:
        flash("Insumo no encontrado.", "error")
    return redirect(url_for('routes_supplies.get_supplies'))


#Actualizar insumo
@routes_supplies.route('/update/<int:supply_id>', methods=['GET', 'POST'])
@admin_required
def update_supply(supply_id):
    supply = Supply.query.get(supply_id)
    if not supply:
        flash("Insumo no encontrado.", "error")
        return redirect(url_for('routes_supplies.get_supplies'))

    if request.method == 'POST':
        supply.name = request.form['name']
        supply.category = request.form['category']
        supply.quantity = request.form['quantity']
        supply.price = request.form['price']

        try:
            supply.quantity = int(supply.quantity)
            supply.price = float(supply.price)
        except ValueError:
            flash("Los valores de cantidad y precio deben ser numéricos.", "error")
            return redirect(url_for('routes_supplies.update_supply', supply_id=supply_id))

        if supply.quantity < 0 or supply.price < 0:
            flash("La cantidad y el precio deben ser mayores o iguales a 0.", "error")
            return redirect(url_for('routes_supplies.update_supply', supply_id=supply_id))
        
        db.session.commit()
        flash("Insumo actualizado.", "success")
        return redirect(url_for('routes_supplies.get_supplies'))

    return render_template('supplies/update_supplies.html', supply=supply, categories=available_categories)
