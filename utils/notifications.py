import sqlite3
from datetime import datetime, timedelta

DB_NAME = "streaming_accounts.db"

def check_reminders():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT service, email, end_date FROM accounts")
    rows = cursor.fetchall()
    conn.close()

    today = datetime.today().date()
    reminders = []

    for service, email, end_date in rows:
        end = datetime.strptime(end_date, "%Y-%m-%d").date()
        reminder_date = end - timedelta(days=3)

        if today == reminder_date:
            reminders.append(f"⚠️ Recordatorio: La cuenta {service} ({email}) vence en 3 días ({end}).")
        elif today == end:
            reminders.append(f"❌ La cuenta {service} ({email}) vence HOY ({end}).")

    return reminders
