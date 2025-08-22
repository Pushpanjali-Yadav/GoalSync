# send_email.py

import smtplib
from email.message import EmailMessage

def send_email_to_user(to_email, habit_name):
    msg = EmailMessage()
    msg['Subject'] = "⚠️ Habit Reminder: 3 Days Missed!"
    msg['From'] = "yourapp@gmail.com"
    msg['To'] = to_email

    msg.set_content(
        f"""Hi there! 👋

You haven't completed your habit **{habit_name}** for 3 days in a row.

Don't break your streak — come back and mark your progress today!

💪 Stay consistent!

- Habit Tracker Team
""")

    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login('yourapp@gmail.com', 'your_app_password')  # Use Gmail App Password
            smtp.send_message(msg)
        print(f"✅ Email sent to {to_email} for habit: {habit_name}")
    except Exception as e:
        print(f"❌ Failed to send email to {to_email}. Error: {e}")
