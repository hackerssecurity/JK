import secrets
from datetime import datetime

from flask import Flask, abort, flash, redirect, request, session, url_for
from flask_login import LoginManager, current_user, logout_user
from flask_sqlalchemy import SQLAlchemy

from app.config import Config


db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.login_message_category = 'warning'


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    from app.routes import register_routes
    register_routes(app)

    @app.before_request
    def apply_session_timeout_and_csrf():
        session.permanent = True

        if request.method == 'POST':
            form_token = request.form.get('csrf_token', '')
            session_token = session.get('csrf_token', '')
            if not form_token or not session_token or form_token != session_token:
                abort(400, description='Invalid CSRF token.')

        if current_user.is_authenticated:
            now = datetime.utcnow().timestamp()
            last_activity = session.get('last_activity')
            lifetime_seconds = int(app.permanent_session_lifetime.total_seconds())

            if last_activity and now - last_activity > lifetime_seconds:
                logout_user()
                session.clear()
                flash('Session expired due to inactivity. Please sign in again.', 'warning')
                return redirect(url_for('login'))

            session['last_activity'] = now

    @app.context_processor
    def inject_csrf_token():
        if 'csrf_token' not in session:
            session['csrf_token'] = secrets.token_urlsafe(32)
        return {'csrf_token': session['csrf_token']}

    with app.app_context():
        db.create_all()

    return app
