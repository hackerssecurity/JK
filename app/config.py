import os


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY', 'change-this-in-production')
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///auth.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Session / cookie hardening
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    SESSION_COOKIE_SECURE = False  # Set True behind HTTPS in production
    REMEMBER_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_SAMESITE = 'Lax'
    REMEMBER_COOKIE_SECURE = False  # Set True behind HTTPS in production
    PERMANENT_SESSION_LIFETIME = 900  # 15 minutes idle timeout

    # Authentication hardening
    MAX_FAILED_LOGINS = 5
    LOCKOUT_DURATION_MINUTES = 15
    MIN_PASSWORD_LENGTH = 10
