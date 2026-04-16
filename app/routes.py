import re
from datetime import datetime

from flask import flash, redirect, render_template, request, session, url_for
from flask_login import current_user, login_required, login_user, logout_user

from app import db
from app.models import User


EMAIL_RE = re.compile(r'^[^@\s]+@[^@\s]+\.[^@\s]+$')


def password_is_strong(password: str, min_length: int) -> tuple[bool, str]:
    if len(password) < min_length:
        return False, f'Password must be at least {min_length} characters long.'
    if not re.search(r'[A-Z]', password):
        return False, 'Password must contain at least one uppercase letter.'
    if not re.search(r'[a-z]', password):
        return False, 'Password must contain at least one lowercase letter.'
    if not re.search(r'\d', password):
        return False, 'Password must contain at least one digit.'
    if not re.search(r'[^A-Za-z0-9]', password):
        return False, 'Password must contain at least one special character.'
    return True, 'Strong password.'


def register_routes(app):
    @app.get('/')
    def index():
        return render_template('index.html')

    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))

        if request.method == 'POST':
            username = request.form.get('username', '').strip()
            email = request.form.get('email', '').strip().lower()
            password = request.form.get('password', '')
            confirm_password = request.form.get('confirm_password', '')

            if not username or not email or not password or not confirm_password:
                flash('All fields are required.', 'danger')
                return render_template('register.html')

            if not EMAIL_RE.match(email):
                flash('Enter a valid email address.', 'danger')
                return render_template('register.html')

            if password != confirm_password:
                flash('Passwords do not match.', 'danger')
                return render_template('register.html')

            is_strong, message = password_is_strong(password, app.config['MIN_PASSWORD_LENGTH'])
            if not is_strong:
                flash(message, 'danger')
                return render_template('register.html')

            existing_user = User.query.filter(
                (User.username == username) | (User.email == email)
            ).first()
            if existing_user:
                flash('A user with that username or email already exists.', 'warning')
                return render_template('register.html')

            user = User(username=username, email=email)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()

            flash('Registration successful. Please sign in.', 'success')
            return redirect(url_for('login'))

        return render_template('register.html')

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))

        if request.method == 'POST':
            username_or_email = request.form.get('username_or_email', '').strip()
            password = request.form.get('password', '')

            if not username_or_email or not password:
                flash('Username/email and password are required.', 'danger')
                return render_template('login.html')

            user = User.query.filter(
                (User.username == username_or_email) | (User.email == username_or_email.lower())
            ).first()

            generic_error = 'Invalid credentials.'
            if not user:
                flash(generic_error, 'danger')
                return render_template('login.html')

            if user.is_locked():
                remaining = int((user.lockout_until - datetime.utcnow()).total_seconds() // 60) + 1
                flash(f'Account is locked. Try again in about {remaining} minute(s).', 'danger')
                return render_template('login.html')

            if not user.check_password(password):
                user.register_failed_attempt(
                    app.config['MAX_FAILED_LOGINS'],
                    app.config['LOCKOUT_DURATION_MINUTES'],
                )
                db.session.commit()

                if user.is_locked():
                    flash('Too many failed attempts. Account temporarily locked.', 'danger')
                else:
                    attempts_left = max(app.config['MAX_FAILED_LOGINS'] - user.failed_login_attempts, 0)
                    flash(f'{generic_error} Attempts left before lockout: {attempts_left}.', 'danger')
                return render_template('login.html')

            user.clear_failed_attempts()
            user.last_login_at = datetime.utcnow()
            db.session.commit()

            # Reduce session fixation risk by dropping any old session content.
            session.clear()
            login_user(user)
            session.permanent = True
            session['last_activity'] = datetime.utcnow().timestamp()

            flash('Login successful.', 'success')
            return redirect(url_for('dashboard'))

        return render_template('login.html')

    @app.get('/dashboard')
    @login_required
    def dashboard():
        return render_template('dashboard.html')

    @app.post('/logout')
    @login_required
    def logout():
        logout_user()
        session.clear()
        flash('You have been logged out.', 'success')
        return redirect(url_for('index'))

    @app.get('/health')
    def health():
        return {'status': 'ok'}
