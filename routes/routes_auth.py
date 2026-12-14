from flask import Blueprint, render_template, request, redirect, url_for, session, get_flashed_messages
from models.users import User
from models.employees import Employee

routes_auth = Blueprint('routes_auth', __name__,)

#Login
@routes_auth.route('/login', methods=['GET', 'POST'] )
def login():

    list(get_flashed_messages())

    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        employee= Employee.query.filter_by(email=email).first()
        if employee and employee.verify_password(password):
            session['id']= employee.id
            session['name']= employee.name
            session['role']= employee.role  
            session['type']= 'employee'
            
            if employee.role == 'Administrador':
                return redirect(url_for('routes_employees.employees_main'))
            else: 
                return redirect(url_for('routes_auth.login'))

        user = User.query.filter_by(email=email).first()
        if user and user.check_password(password):
            session['id'] = user.id
            session['name'] = user.name
            session['role'] = 'user'
            session['type'] = 'user'
            return redirect(url_for('routes_users.home'))
        else:
            return render_template('login.html', error="Credenciales inválidas",body_class='login-page',title='Inicio Sesion')
    return render_template('login.html', body_class='login-page',title='Inicio Sesion')

#Logout
@routes_auth.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('routes_auth.login'))