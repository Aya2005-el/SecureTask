import os

from flask import Flask
from flask_wtf.csrf import CSRFProtect

from app.models import init_db

csrf = CSRFProtect()


def create_app():
    app = Flask(__name__)

    secret = os.environ.get("SECRET_KEY")
    if not secret:
        if os.environ.get("APP_ENV") == "production":
            raise RuntimeError("SECRET_KEY manquante")
        secret = "dev-only-" + os.urandom(16).hex()
    app.config["SECRET_KEY"] = secret

    # Cookies de session durcis
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

    csrf.init_app(app)

    init_db()

    from app.routes import main
    app.register_blueprint(main)

    @app.after_request
    def security_headers(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; frame-ancestors 'none'; "
            "form-action 'self'; base-uri 'self'"
        )
        response.headers["Permissions-Policy"] = (
            "geolocation=(), microphone=(), camera=()"
        )
        response.headers["Cross-Origin-Opener-Policy"] = "same-origin"
        response.headers["Cross-Origin-Embedder-Policy"] = "require-corp"
        response.headers["Cross-Origin-Resource-Policy"] = "same-origin"
        return response

    return app
