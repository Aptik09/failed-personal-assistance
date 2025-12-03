"""Reminders and scheduling for Drona.

Features:
- Set reminders with date/time
- Background reminder checker (via Windows Task Scheduler or polling)
- Persistent reminder storage in SQLite

Usage:
  python reminders.py --add "Study Python" 2025-11-26 14:30
  python reminders.py --list
  python reminders.py --check    # Check for due reminders
"""
import os
import sqlite3
import datetime
import argparse
from drona import DATA_DIR

REMINDER_DB = os.path.join(DATA_DIR, "reminders.db")


def ensure_reminders_db():
    """Create reminders table if it doesn't exist."""
    conn = sqlite3.connect(REMINDER_DB)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS reminders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        due_at TEXT NOT NULL,
        completed INTEGER DEFAULT 0,
        created_at TEXT
    )
    """)
    conn.commit()
    conn.close()


def add_reminder(title: str, due_date: str, due_time: str = "09:00"):
    """Add a reminder. Format: due_date='YYYY-MM-DD', due_time='HH:MM'"""
    ensure_reminders_db()
    conn = sqlite3.connect(REMINDER_DB)
    cur = conn.cursor()
    try:
        due_at = f"{due_date}T{due_time}:00"
        datetime.datetime.fromisoformat(due_at)  # Validate format
    except ValueError:
        print("Invalid date/time format. Use YYYY-MM-DD HH:MM")
        return False
    
    created_at = datetime.datetime.utcnow().isoformat()
    cur.execute(
        "INSERT INTO reminders (title, due_at, created_at) VALUES (?, ?, ?)",
        (title, due_at, created_at)
    )
    conn.commit()
    rid = cur.lastrowid
    conn.close()
    print(f"Reminder added: id={rid}, '{title}' at {due_at}")
    return True


def list_reminders(completed: bool = False):
    """List reminders. If completed=False, show pending only."""
    ensure_reminders_db()
    conn = sqlite3.connect(REMINDER_DB)
    cur = conn.cursor()
    status = 0 if not completed else 1
    cur.execute("SELECT id, title, due_at FROM reminders WHERE completed=? ORDER BY due_at", (status,))
    rows = cur.fetchall()
    conn.close()
    return rows


def check_due_reminders():
    """Check for reminders due now and mark them as completed."""
    ensure_reminders_db()
    now = datetime.datetime.utcnow()
    conn = sqlite3.connect(REMINDER_DB)
    cur = conn.cursor()
    cur.execute("SELECT id, title, due_at FROM reminders WHERE completed=0 ORDER BY due_at")
    rows = cur.fetchall()
    
    due = []
    for rid, title, due_at_str in rows:
        try:
            due_at = datetime.datetime.fromisoformat(due_at_str)
            # Check if due (within the last hour)
            if now >= due_at and (now - due_at).total_seconds() < 3600:
                due.append((rid, title, due_at_str))
        except ValueError:
            pass
    
    # Mark as completed
    for rid, _, _ in due:
        cur.execute("UPDATE reminders SET completed=1 WHERE id=?", (rid,))
    conn.commit()
    conn.close()
    
    return due


def complete_reminder(rid: int):
    """Mark a reminder as completed."""
    ensure_reminders_db()
    conn = sqlite3.connect(REMINDER_DB)
    cur = conn.cursor()
    cur.execute("UPDATE reminders SET completed=1 WHERE id=?", (rid,))
    conn.commit()
    conn.close()
    print(f"Reminder {rid} marked completed.")


def delete_reminder(rid: int):
    """Delete a reminder."""
    ensure_reminders_db()
    conn = sqlite3.connect(REMINDER_DB)
    cur = conn.cursor()
    cur.execute("DELETE FROM reminders WHERE id=?", (rid,))
    conn.commit()
    deleted = cur.rowcount
    conn.close()
    return deleted > 0


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--add", help="Add reminder: --add 'Title' 'YYYY-MM-DD' 'HH:MM'", nargs=3)
    p.add_argument("--list", action="store_true", help="List pending reminders")
    p.add_argument("--list-all", action="store_true", help="List all reminders")
    p.add_argument("--check", action="store_true", help="Check for due reminders")
    p.add_argument("--complete", type=int, help="Mark reminder as completed")
    args = p.parse_args()
    
    if args.add:
        add_reminder(args.add[0], args.add[1], args.add[2])
    elif args.list:
        rows = list_reminders(completed=False)
        print("Pending reminders:")
        for r in rows:
            print(f"  {r[0]}) {r[1]} — {r[2]}")
    elif args.list_all:
        rows = list_reminders(completed=False)
        rows.extend(list_reminders(completed=True))
        print("All reminders:")
        for r in rows:
            print(f"  {r[0]}) {r[1]} — {r[2]}")
    elif args.check:
        due = check_due_reminders()
        if due:
            print(f"⏰ {len(due)} reminder(s) due:")
            for rid, title, due_at in due:
                print(f"  - {title} ({due_at})")
        else:
            print("No reminders due.")
    elif args.complete:
        complete_reminder(args.complete)
    else:
        print("Use --add, --list, --check, or --complete")


if __name__ == '__main__':
    main()
