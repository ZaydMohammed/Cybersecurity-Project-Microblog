import os
class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'default-secret-key')
    SQLALCHEMY_DATABASE_URI = 'sqlite:///site.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    LANGUAGES = ['en', 'es']
    SESSION_COOKIE_SECURE = True
    REMEMBER_COOKIE_DURATION = 86400
    WTF_CSRF_ENABLED = True
    SESSION_COOKIE_HTTPONLY = True