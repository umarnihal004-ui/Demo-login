"""
app.py - Main Flask application for the Secure Login System.

Features:
  - User registration with name, email, username, and hashed password
  - User authentication with hashed passwords (Werkzeug Security)
  - Flask session management for login state
  - Protected dashboard route (redirects unauthenticated users)
  - Automatic SQLite database & sample admin account creation on first run
"""

import os
import re
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User

# ---------------------------------------------------------------------------
# App Configuration
# ---------------------------------------------------------------------------

app = Flask(__name__)

# Secret key for signing session cookies – required for Flask sessions
app.config['SECRET_KEY'] = os.urandom(24).hex()

# SQLite database file stored alongside app.py
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'database.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Bind SQLAlchemy to this Flask app
db.init_app(app)

# ---------------------------------------------------------------------------
# Database Initialization & Seed Data
# ---------------------------------------------------------------------------

def init_database():
    """
    Create all tables and insert a default admin user if the database
    is empty. Called once on first startup.
    """
    db.create_all()

    # Only seed if no users exist yet
    if User.query.count() == 0:
        hashed_password = generate_password_hash('admin123', method='pbkdf2:sha256')
        admin_user = User(
            name='Administrator',
            email='admin@secureportal.com',
            username='admin',
            password=hashed_password
        )
        db.session.add(admin_user)
        db.session.commit()
        print(' * Default admin account created  (username: admin)')


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route('/')
def index():
    """GET / — Display the login page."""
    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    """
    GET  /register — Display the registration page.
    POST /register — Create a new user account.

    Validates:
      - All fields are filled
      - Email format is valid
      - Username is at least 3 characters
      - Password is at least 6 characters
      - Username and email are not already taken
    """
    if request.method == 'GET':
        return render_template('register.html')

    # --- Collect form data ---
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()
    username = request.form.get('username', '').strip()
    password = request.form.get('password', '')
    confirm_password = request.form.get('confirm_password', '')

    # --- Validate empty fields ---
    if not name or not email or not username or not password or not confirm_password:
        flash('All fields are required.', 'error')
        return redirect(url_for('register'))

    # --- Validate email format ---
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_pattern, email):
        flash('Please enter a valid email address.', 'error')
        return redirect(url_for('register'))

    # --- Validate username length ---
    if len(username) < 3:
        flash('Username must be at least 3 characters long.', 'error')
        return redirect(url_for('register'))

    # --- Validate password length ---
    if len(password) < 6:
        flash('Password must be at least 6 characters long.', 'error')
        return redirect(url_for('register'))

    # --- Validate passwords match ---
    if password != confirm_password:
        flash('Passwords do not match.', 'error')
        return redirect(url_for('register'))

    # --- Check if username already exists ---
    if User.query.filter_by(username=username).first():
        flash('Username is already taken. Please choose another.', 'error')
        return redirect(url_for('register'))

    # --- Check if email already exists ---
    if User.query.filter_by(email=email).first():
        flash('An account with this email already exists.', 'error')
        return redirect(url_for('register'))

    # --- Create new user with hashed password ---
    hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
    new_user = User(
        name=name,
        email=email,
        username=username,
        password=hashed_password
    )
    db.session.add(new_user)
    db.session.commit()

    flash('Registration successful! Please log in.', 'success')
    return redirect(url_for('index'))


@app.route('/login', methods=['POST'])
def login():
    """
    POST /login — Validate credentials and create a session.

    Steps:
      1. Receive username & password from the form.
      2. Validate that neither field is empty.
      3. Look up the username in the database (parameterized via SQLAlchemy).
      4. Compare the entered password against the stored hash.
      5. On success → create session & redirect to /dashboard.
         On failure → flash an error and redirect to login page.
    """

    username = request.form.get('username', '').strip()
    password = request.form.get('password', '')

    # --- Validate empty fields ---
    if not username or not password:
        flash('Please enter both username and password.', 'error')
        return redirect(url_for('index'))

    # --- Query user by username (parameterized via ORM) ---
    user = User.query.filter_by(username=username).first()

    if user and check_password_hash(user.password, password):
        # Credentials are valid — create session
        session['logged_in'] = True
        session['username'] = user.username
        session['name'] = user.name
        session['email'] = user.email
        return redirect(url_for('dashboard'))
    else:
        # Invalid credentials
        flash('Invalid Username or Password', 'error')
        return redirect(url_for('index'))


@app.route('/dashboard')
def dashboard():
    """
    GET /dashboard — Protected page, accessible only after login.

    If the user is not logged in (no session), they are redirected
    back to the login page.
    """
    if not session.get('logged_in'):
        flash('Please log in to access the dashboard.', 'error')
        return redirect(url_for('index'))

    return render_template(
        'dashboard.html',
        username=session.get('username'),
        name=session.get('name'),
        email=session.get('email')
    )


@app.route('/logout')
def logout():
    """
    GET /logout — Destroy the session and redirect to the login page.
    """
    session.clear()
    flash('You have been logged out successfully.', 'success')
    return redirect(url_for('index'))


# ---------------------------------------------------------------------------
# Entry Point
# ---------------------------------------------------------------------------

if __name__ == '__main__':
    with app.app_context():
        init_database()

    # Run the development server on localhost:5000
    app.run(debug=True, host='127.0.0.1', port=5000)
