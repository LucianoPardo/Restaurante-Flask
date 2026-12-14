from flask import Flask, render_template, session, redirect, url_for
from models.db import db
from config.config import DATABASE_CONNECTION_URI
from routes.routes_employees import routes_employees
from routes.routes_sells import routes_sells
from routes.routes_supplies import routes_supplies
from routes.routes_auth import routes_auth
from routes.routes_users import routes_users

# Initialize Flask app

app = Flask(__name__)

#database configuration
app.config['SQLALCHEMY_DATABASE_URI']= DATABASE_CONNECTION_URI
app.config ['SQLALCHEMY_TRACK_MODIFICATIONS']=False
app.secret_key='secretkey'

#Register Blueprints 
app.register_blueprint(routes_employees)
app.register_blueprint(routes_sells)
app.register_blueprint(routes_supplies)
app.register_blueprint(routes_auth)
app.register_blueprint(routes_users)
db.init_app(app)

#Simple route (decoradores: funciones que llaman a otra funcion)
@app.route('/')
def home ():
    return render_template('login.html')

#create database tables before the first request
with app.app_context():
    #db.drop_all()
    db.create_all()

#Run the app

if __name__ =='__main__': 
    app.run(debug=True)#Para no tener que estar levantando el servidor

