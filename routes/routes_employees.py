from flask import Blueprint, render_template, redirect, flash, url_for, request
from models.db import db
from models.employees import Employee
from utils.decorators import admin_required

routes_employees = Blueprint ('routes_employees', __name__, url_prefix='/employees')

#Mostrar panel admin
@routes_employees.route('/', methods=['GET'])
@admin_required
def employees_main():
    return render_template('employees/main.html')

#Mostrar los empleados
@routes_employees.route('/getemployees', methods=['GET'])
@admin_required
def get_employees():
    employees=Employee.query.all()
    return render_template('employees/employees.html', employees=employees)

#Eliminar empleado
@routes_employees.route('/delete/<int:employee_id>', methods= ['POST'])
@admin_required
def delete_employee(employee_id): 
    employee = Employee.query.get(employee_id)
    if employee is None:
        flash("El empleado no existe.", "error")
        return redirect(url_for('routes_employees.get_employees'))
    db.session.delete(employee)
    db.session.commit()
    return redirect(url_for('routes_employees.get_employees'))


#Mostrar empleado
@routes_employees.route('/update/<int:employee_id>', methods=['GET'])
@admin_required
def edit_employee(employee_id):
    employee = Employee.query.get(employee_id)
    return render_template('employees/edit_employee.html', employee=employee)

#Actualizar datos
@routes_employees.route('/update/<int:employee_id>', methods= ['POST'])
@admin_required
def update_employee(employee_id):
    employee = Employee.query.get(employee_id)
    employee.name = request.form['name']
    employee.surname = request.form['surname']
    employee.email = request.form['email']
    employee.role = request.form['role']
    new_password = request.form.get('password')
    
    if new_password:
        employee.hash_password(new_password)

    db.session.commit()

    return redirect(url_for('routes_employees.get_employees'))


# Crear empleado 
@routes_employees.route('/create', methods= ['GET','POST'])
@admin_required
def create_employee():
    if request.method == 'POST':
        name = request.form['name']
        surname = request.form['surname']
        email = request.form['email']
        password = request.form['password']
        role = request.form['role']

        #Verifica la existencia de un empleado por el email
        existing_employee = Employee.query.filter((Employee.email == email)).first()
        if existing_employee:
            flash("Ya existe un empleado con ese email.", "error")
            return redirect(url_for('routes_employees.create_employee'))

        # Si no existe, crea el nuevo empleado
        new_employee = Employee(name=name, surname=surname, email=email, password=password, role=role)
        new_employee.hash_password(password)    
        db.session.add(new_employee)
        db.session.commit()
        flash("Empleado creado exitosamente.", "success")
        return redirect(url_for('routes_employees.get_employees'))

    return render_template('employees/create_employee.html')
