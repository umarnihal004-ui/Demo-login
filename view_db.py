import sqlite3

def view_database():
    # Connect to the SQLite database file
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    try:
        # Fetch all rows from the user table
        cursor.execute("SELECT id, name, email, username, password FROM user")
        rows = cursor.fetchall()
        
        print("\n" + "="*80)
        print("📁 SECURE USER DATABASE (database.db)")
        print("="*80)
        print(f"{'ID':<4} | {'Full Name':<16} | {'Email':<25} | {'Username':<12} | {'Hashed Password (Werkzeug Hash)'}")
        print("-"*80)
        
        for row in rows:
            user_id, name, email, username, password = row
            # Truncate hash for clean output
            short_hash = password[:30] + "..."
            print(f"{user_id:<4} | {name:<16} | {email:<25} | {username:<12} | {short_hash}")
            
        print("-"*80)
        print(f"Total Registered Users: {len(rows)}")
        print("="*80 + "\n")
        
    except sqlite3.OperationalError:
        print("\n❌ Error: Database table 'user' not found. Make sure app.py has run at least once to initialize the database.\n")
    finally:
        conn.close()

if __name__ == '__main__':
    view_database()
