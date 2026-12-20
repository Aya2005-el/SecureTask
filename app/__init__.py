import os
from flask import Flask
from flask_wtf.csrf import CSRFProtect
from app.models import init_db

csrf = CSRFProtect()


def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY",
        "dev-secret-key-change-before-deployment"
    )

    csrf.init_app(app)

    init_db()

    from app.routes import main
    app.register_blueprint(main)

    return app
