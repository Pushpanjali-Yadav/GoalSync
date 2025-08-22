#!/usr/bin/env python3
# check_habit_inactivity.py

import sqlite3
from datetime import date, timedelta
from send_email import send_email_to_user

def check_habit_inactivity():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    today = date.today()

    # Get all habits with user emails
    cursor.execute("""
        SELECT habits.id, habits.name, habits.user_id, users.email
        FROM habits
        JOIN users ON habits.user_id = users.id
    """)
    habits = cursor.fetchall()

    for habit_id, habit_name, user_id, email in habits:
        missed_days = 0

        for i in range(1, 4):  # Check the last 3 days
            check_date = (today - timedelta(days=i)).isoformat()

            cursor.execute("""
                SELECT status FROM habit_log
                WHERE habit_id = ? AND date = ?
            """, (habit_id, check_date))

            result = cursor.fetchone()

            if not result or result[0] == 0:
                missed_days += 1

        if missed_days == 3:
            send_email_to_user(email, habit_name)

    conn.close()

if __name__ == "__main__":
    check_habit_inactivity()
