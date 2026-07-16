"""
models.py - SQLAlchemy database models for the Login System.

Defines the Users table with id, name, email, username, and hashed password fields.
Passwords are NEVER stored in plain text.
"""

from flask_sqlalchemy import SQLAlchemy

# Initialize SQLAlchemy instance (bound to Flask app in app.py)
db = SQLAlchemy()


class User(db.Model):
    """
    User model representing the 'user' table in SQLite.

    Attributes:
        id       - Primary key, auto-incremented integer.
        name     - Full name of the user (max 120 chars).
        email    - Unique email address (max 120 chars).
        username - Unique, non-nullable string (max 80 chars).
        password - Hashed password string (max 256 chars). Never plain text.
    """
    __tablename__ = 'user'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(256), nullable=False)

    def __repr__(self):
        return f'<User {self.username}>'
