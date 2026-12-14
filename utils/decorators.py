from functools import wraps
from flask import session, redirect, url_for, flash


def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'id' not in session:
            flash('Por favor, inicie sesión para acceder a esta página.', 'error')
            return redirect(url_for('routes_auth.login'))
        return f(*args, **kwargs)
    return decorated_function


def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if (
            session.get('type') != 'employee' or
            session.get('role') != 'Administrador'
        ):
            flash('Acceso denegado. Solo administradores pueden ingresar.', 'error')
            return redirect(url_for('routes_auth.login'))
        return f(*args, **kwargs)
    return decorated_function

def user_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if (
            session.get('type') != 'user'
        ):
            flash('Acceso denegado. Solo administradores pueden ingresar.', 'error')
            return redirect(url_for('routes_auth.login'))
        return f(*args, **kwargs)
    return decorated_function

