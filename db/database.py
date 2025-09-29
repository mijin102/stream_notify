import sqlite3
from datetime import datetime, timedelta

DB_NAME = "streaming_accounts.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS accounts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            service TEXT NOT NULL,
            email TEXT NOT NULL,
            password TEXT NOT NULL,
            start_date TEXT NOT NULL,
            end_date TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def add_account(service, email, password, start_date, days=30):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    start = datetime.strptime(start_date, "%Y-%m-%d")
    end = start + timedelta(days=days)
    cursor.execute("""
        INSERT INTO accounts (service, email, password, start_date, end_date)
        VALUES (?, ?, ?, ?, ?)
    """, (service, email, password, start_date, end.strftime("%Y-%m-%d")))
    conn.commit()
    conn.close()

def list_accounts():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id, service, email, start_date, end_date FROM accounts")
    rows = cursor.fetchall()
    conn.close()
    return rows

def delete_account(account_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM accounts WHERE id = ?", (account_id,))
    conn.commit()
    conn.close()

def update_account(account_id, service=None, email=None, password=None, start_date=None, days=None):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Obtener datos actuales
    cursor.execute("SELECT service, email, password, start_date, end_date FROM accounts WHERE id = ?", (account_id,))
    row = cursor.fetchone()
    if not row:
        conn.close()
        return False  # No existe la cuenta

    current_service, current_email, current_password, current_start, current_end = row

    # Usar valores nuevos si se pasan, si no conservar actuales
    service = service or current_service
    email = email or current_email
    password = password or current_password
    start_date = start_date or current_start

    if days:
        from datetime import datetime, timedelta
        start = datetime.strptime(start_date, "%Y-%m-%d")
        end_date = start + timedelta(days=days)
        end_date = end_date.strftime("%Y-%m-%d")
    else:
        end_date = current_end

    cursor.execute("""
        UPDATE accounts
        SET service = ?, email = ?, password = ?, start_date = ?, end_date = ?
        WHERE id = ?
    """, (service, email, password, start_date, end_date, account_id))

    conn.commit()
    conn.close()
    return True
