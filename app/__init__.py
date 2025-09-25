from flask import Flask, request
from config import Config
from app.extensions import db, login_manager, babel, csrf
from app.routes import main_bp
from app.models import User, AnonymousUser

def get_locale():
    return request.accept_languages.best_match(['en', 'es'])

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    csrf.init_app(app)
    app.config['SESSION_COOKIE_SECURE'] = True
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'main.login'
    login_manager.session_protection = 'strong'
    login_manager.anonymous_user = AnonymousUser

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.filter_by(alternative_id=user_id).first()

    @login_manager.request_loader
    def load_user_from_request(request):
        api_key = request.headers.get('Authorization')
        if api_key:
            return User.query.filter_by(api_token=api_key).first()
        return None

    babel.init_app(app, locale_selector=get_locale)

    app.register_blueprint(main_bp)
    return app