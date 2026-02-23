import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from markdown2 import markdown

db = SQLAlchemy()
login = LoginManager()
login.login_view = 'login'


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret')
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, '..', 'app.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    login.init_app(app)
    Migrate(app, db)

    # register a jinja filter to render markdown in templates
    app.jinja_env.filters['markdown'] = lambda text: markdown(text or '', extras=["fenced-code-blocks", "tables"]) 

    with app.app_context():
        # import routes and models so they are registered
        from . import routes, models  # noqa: F401
        db.create_all()

    return app
