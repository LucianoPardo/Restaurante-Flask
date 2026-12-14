from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from models.users import User
from models.reserve import Reserve
from models.db import db
from utils.decorators import login_required, user_required

routes_users = Blueprint('routes_users', __name__)

#Mostrar home
@routes_users.route('/')
@login_required
@user_required
def home():
    user = session.get('id')
    user = User.query.get(user)
    return render_template('users/home.html', user=user, title="Inicio")

#Ruta simple
@routes_users.route('/new', methods=['POST'])
def add_user():
    if request.method == 'POST':
        name = request.form['name'].capitalize()
        last_name = request.form['last_name']
        email = request.form['email']
        password = request.form['password']

        existing_user = User.query.filter_by(email=email).first()
        if existing_user:
            return render_template('register.html', error="El usuario ya existe")
        
        new_user = User(name, last_name, None, None, email, password)
        db.session.add(new_user)
        db.session.commit()
        return redirect('/')
    return render_template('routes_users.register', title="Registrarse")

@routes_users.route('/register')
def register():
    return render_template('register.html', body_class='register-page', title='Registrarse')

#Ruta simple
@routes_users.route('/update/<id>', methods = ['POST', 'GET'])
@login_required
@user_required
def update_user(id):
    user = User.query.get(id)
    if request.method == 'POST':
        user.name = request.form['name']
        user.last_name = request.form['last_name']
        user.direccion = request.form['direccion']
        user.celular = request.form['celular']
        user.email = request.form['email']
        user.password = request.form['password']
        
        
        db.session.commit()
        return redirect(url_for("routes_users.perfil"))
    
    return render_template('users/update.html', user = user)

@routes_users.route('/perfil')
@login_required
@user_required
def perfil():
    user_id = session.get('id')
    if not user_id:
        return redirect(url_for('routes_auth.login'))

    user = User.query.get(user_id)
    if not user:
        return "Usuario no encontrado", 404

    return render_template('users/perfil_user.html', user=user, title = 'Perfil')


@routes_users.route('/menu')
@login_required
@user_required
def menu():
    return render_template('users/menu.html', title = 'Menu')

@routes_users.route('/platos')
@login_required
@user_required
def platos():
    return render_template('users/platos.html', title = 'Platos')

@routes_users.route('/bebidas')
@login_required
@user_required
def bebidas():
    return render_template('users/bebidas.html', title = 'Bebidas')

@routes_users.route('/postres')
@login_required
@user_required
def postres():
    return render_template('users/postres.html', title = 'Postres')

@routes_users.route('/ensaladas')
@login_required
@user_required
def ensaladas():
    return render_template('users/ensaladas.html', title = 'Ensaladas')


@routes_users.route('/reservar', methods=['POST'])
@login_required
@user_required
def reservar():
    user_id = session.get('id') 
    reservas_existentes = Reserve.query.filter_by(user_id=user_id).count()
    
    if reservas_existentes >= 3:
        flash('Ya tienes el máximo de 3 reservas activas.', 'warning')
        return redirect(url_for('routes_users.mis_reservas'))
    
    fecha = request.form['fecha']
    numero_personas = request.form['numero_personas']
    comentario = request.form['comentario']

    reserva = Reserve(
        fecha=fecha,
        numero_personas=numero_personas,
        comentario=comentario,
        user_id=user_id
    )

    db.session.add(reserva)
    db.session.commit()

    flash('Reserva creada con éxito.', 'success')
    return redirect(url_for('routes_users.home'))

@routes_users.route('/mis_reservas')
#@login_required
def mis_reservas():
    user_id = session.get('id')
    user = User.query.get(user_id)
    reservas = Reserve.query.filter_by(user_id=user_id).all()
    return render_template('users/reservas.html', reservas=reservas, user = user, title = 'Mis Reservas')
