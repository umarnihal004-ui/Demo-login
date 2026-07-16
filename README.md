# 🔐 Secure Login System

A full-stack web application providing secure user authentication built with **Flask**, **SQLite**, and **pure HTML/CSS**.

## Features

- Modern, responsive login portal with professional blue-gradient design
- Password hashing using Werkzeug Security (`pbkdf2:sha256`)
- Flask session-based authentication
- Protected dashboard — unauthenticated users are redirected to login
- SQLAlchemy ORM with parameterized queries (SQL injection safe)
- Automatic database creation and admin account seeding on first run

## Project Structure

```
login_system/
├── app.py              # Flask application & routes
├── models.py           # SQLAlchemy User model
├── requirements.txt    # Python dependencies
├── database.db         # SQLite database (auto-created)
├── templates/
│   ├── login.html      # Login page
│   └── dashboard.html  # Protected dashboard
├── static/
│   ├── css/
│   │   └── style.css   # Complete stylesheet
│   └── images/         # Image assets (if any)
└── README.md           # This file
```

## Getting Started

### 1. Create a Virtual Environment

```bash
cd login_system
python -m venv venv
```

### 2. Activate the Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

The server will start and automatically:
- Create the `database.db` SQLite file
- Seed a default **admin** account

### 5. Open in Browser

Navigate to:

```
http://127.0.0.1:5000
```

## Default Credentials

| Username | Password   |
|----------|------------|
| admin    | admin123   |

> ⚠️ **Change the default password** in a production environment.

## Security Highlights

| Feature                      | Implementation                       |
|------------------------------|--------------------------------------|
| Password storage             | Hashed with `pbkdf2:sha256`          |
| Session management           | Flask signed cookies                 |
| Route protection             | Session check on `/dashboard`        |
| Input validation             | Empty-field checks server-side       |
| Database queries             | Parameterized via SQLAlchemy ORM     |

## Tech Stack

- **Frontend:** HTML5, CSS3 (no Bootstrap, no JS frameworks)
- **Backend:** Python Flask
- **Database:** SQLite via Flask-SQLAlchemy
- **Security:** Werkzeug Security

## License

This project is provided for educational purposes. Use and modify freely.
