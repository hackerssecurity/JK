# Secure Authentication System with Attack Simulation

This project implements a secure authentication module for the ECE 574 final project. It includes:

- User registration and login
- Secure password hashing
- Session-based authentication
- Account lockout after repeated failures
- Attack simulation scripts for evaluation
- Security invariants documentation

## Project Structure

```text
secure_auth_project/
├── app/
│   ├── __init__.py
│   ├── config.py
│   ├── models.py
│   ├── routes.py
│   └── templates/
├── attacks/
│   ├── helper.py
│   ├── register_demo_user.py
│   ├── brute_force_demo.py
│   ├── lockout_verification.py
│   ├── protected_route_test.py
│   └── session_cookie_inspection.py
├── docs/
│   ├── SECURITY_INVARIANTS.md
│   └── EVALUATION_TEMPLATE.md
├── .gitignore
├── requirements.txt
├── run.py
└── README.md
```

## Security Features Implemented

### 1. Secure password storage
Passwords are hashed using Werkzeug's secure password hashing before storage. Plaintext passwords are never stored in the database.

### 2. Session management
- Authenticated routes are protected using `Flask-Login`
- Sessions expire after 15 minutes of inactivity
- Session data is cleared on login and logout to reduce session fixation risk
- Cookies are configured with `HttpOnly` and `SameSite=Lax`

### 3. Account lockout
- Maximum failed logins: **5**
- Lockout duration: **15 minutes**
- Failed counter resets after a successful login

### 4. Basic form protection
POST forms include a CSRF token stored in the user session and validated server-side.

## Local Setup

### Step 1: Create a virtual environment

**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS/Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 2: Install dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the app
```bash
python run.py
```

The app will start at:
```text
http://127.0.0.1:5000
```

## How to Demonstrate the Project

### Normal secure workflow
1. Open `/register`
2. Create a user with a strong password
3. Open `/login`
4. Sign in
5. Access `/dashboard`
6. Log out

### Attack simulation workflow
Run these while the Flask app is running:

```bash
python attacks/register_demo_user.py
python attacks/protected_route_test.py
python attacks/brute_force_demo.py
python attacks/lockout_verification.py
python attacks/session_cookie_inspection.py
```

## What Each Attack Script Shows

- `register_demo_user.py` creates a demo user for testing
- `protected_route_test.py` shows that `/dashboard` cannot be accessed without authentication
- `brute_force_demo.py` simulates repeated wrong passwords and triggers account lockout
- `lockout_verification.py` shows that even the correct password is blocked during lockout
- `session_cookie_inspection.py` prints cookie attributes for discussion in the report

## Suggested Report Sections

1. Introduction
2. System architecture
3. Threat model
4. Authentication design
5. Security controls implemented
6. Attack simulations
7. Results and mitigation effectiveness
8. Security invariants
9. Limitations and future work

## GitHub Submission Steps

```bash
git init
git add .
git commit -m "Initial secure auth project"
git branch -M main
git remote add origin <your-github-repo-url>
git push -u origin main
```

## Notes for Production Hardening

For a real deployment, update these:
- Change `SECRET_KEY`
- Set `SESSION_COOKIE_SECURE=True`
- Use HTTPS
- Move from SQLite to PostgreSQL/MySQL
- Add rate limiting
- Add MFA
- Add email verification and password reset

