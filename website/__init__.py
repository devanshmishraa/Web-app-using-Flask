from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os
from os import path
from flask_login import LoginManager

db = SQLAlchemy()
DB_NAME = "database.db"
def create_app():
    app = Flask(__name__)
    db_path = os.path.join(os.path.dirname(__file__), DB_NAME)

    app.config['SECRET_KEY'] = 'jfsldjhsfd;lf'
    app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'

    db.init_app(app)

    

    from .views import views
    from .auth import auth
    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(auth, url_prefix='/')

    from .models import User, Note
    create_database(app)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(id):
        return User.query.get(int(id))

    return app



def create_database(app):
    db_path = os.path.join(os.path.dirname(__file__), DB_NAME)
    print(f"Checking if database exists at: {db_path}")
    if not os.path.exists(db_path):
        print("Database not found. Creating...")
        with app.app_context():
            db.create_all()
            print("Created Database!")
    else:
        print("Database already exists.")

