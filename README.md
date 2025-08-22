# Habit Heatmap Tracker 🌱🔥
Track habits, visualize progress, and stay consistent with a colorful heatmap and streak reminders.

[![License](https://img.shields.io/badge/License-MIT-green)](./LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10-blue)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Framework-black)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-blueviolet)](https://www.sqlite.org/index.html)
[![Bootstrap](https://img.shields.io/badge/UI-Bootstrap-7952B3)](https://getbootstrap.com/)
[![Status](https://img.shields.io/badge/Status-Active-success)](#)

---

## 📑 Table of Contents

- [About the Project](#about-the-project)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Screenshots](#screenshots)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)


---

## 📖 About the Project
The **Habit Heatmap Tracker** is a Flask-based web application designed to help users build positive routines.
It lets you track daily habits, visualize progress using a heatmap, and receive reminders when you miss streaks.

---

## 🚀 Features
- ✅ User registration & login (secure authentication)
- ✅ Track habits daily with a calendar view
- ✅ Heatmap visualization for consistency
- ✅ Email reminders for missed habits
- ✅ Progress insights & streak tracking
- ✅ Mobile-friendly responsive design

---

## 🛠 Tech Stack
- **Backend:** Flask, Python
- **Frontend:** HTML, CSS, JavaScript, Bootstrap
- **Database:** SQLite
- **Extras:** Chart.js, Cron Jobs for reminders

---

## 📂 Project Structure

```plaintext
Habit-Heatmap-Tracker/
│
├── app.py                # Main Flask application
├── daily_reminder.py     # Logic for habit reminders
├── send_email.py         # Email sending utility
├── database.db           # SQLite database
│
├── templates/            # HTML templates
│   ├── layout.html
│   ├── index.html
│   ├── register.html
│   └── dashboard.html
│
├── static/               # CSS, JavaScript, images
│   ├── style.css
│   └── heatmap.js
│
├── README.md             # Project documentation
└── requirements.txt      # Dependencies

## ⚡ Installation

Follow these steps to set up the project locally:

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/habit-heatmap-tracker.git
cd habit-heatmap-tracker

python -m venv venv
# Linux/Mac
source venv/bin/activate
# Windows
venv\Scripts\activate

pip install -r requirements.txt

flask shell
>>> from app import db
>>> db.create_all()
>>> exit()

flask run


---

## Step 3: Fix screenshot paths

Make sure all images exist in your repo under the `SS` folder (case-sensitive!) and update paths like this:

```markdown
### 1. Homepage / Landing Page
![Homepage](SS/homepage.png)

### 2. User Registration & Login
![Register](SS/register.png)

### 3. Dashboard – Heatmap View
![Dashboard](SS/dashboard.png)

### 4. Add & Manage Habits
![Add Habits](SS/add_habit.png)

### 5. Email Reminder Notification
![Email Reminder](SS/email_reminder.png)


## 🎯 Usage

Once the project is installed and running, you can use it as follows:

1. **Register / Login**
   - Create a new account or log in with existing credentials.
   - Passwords are securely hashed for safety.

2. **Add Habits**
   - Enter daily habits (e.g., Exercise, Reading, Meditation).
   - You can manage multiple habits.

3. **Track Daily Progress**
   - Mark habits as *completed* or *missed* each day.
   - Progress is stored in the SQLite database.

4. **View Heatmap Dashboard**
   - See a colorful calendar-based heatmap of your consistency.
   - Green = completed, Red = missed.

5. **Streak Reminders**
   - Email notifications are sent if habits are missed for 3 consecutive days (via cron job).

6. **Visual Insights**
   - Pie chart and progress metrics give you a snapshot of your habit journey.

---

📌 Example workflow:
- Register → Add "Morning Walk" habit → Mark completed daily → Check heatmap for streaks.

## 🖼 Screenshots

### 1. Homepage / Landing Page
![Homepage](SS/habit.jpeg)
*Clean and simple landing page introducing the Habit Heatmap Tracker.*

---

### 2. User Registration & Login
![Register](SS/images/habit.jpeg)
*Secure user registration and login system with hashed passwords.*

---

### 3. Dashboard – Heatmap View
![Dashboard](SS/images/habit.jpeg)
*Colorful heatmap visualization showing daily habit progress.*

---

### 4. Add & Manage Habits
![Add Habits](SS/habit.jpeg)
*Easily add new habits and track them over time.*

---

###Email Reminder Notification
![Email Reminder](screenshots/email_reminder.png)
*Automated email reminder if habits are missed for 3 consecutive days.*

## 🤝 Contributing
This project was created as part of **CS50’s Final Project**.
Contributions are welcome to improve and extend the Habit Heatmap Tracker.

To contribute:
1. Fork the repository
2. Create a new branch (`git checkout -b feature-name`)
3. Commit your changes (`git commit -m 'Add some feature'`)
4. Push to the branch (`git push origin feature-name`)
5. Open a Pull Request

---

## 📜 License
This project is licensed under the **MIT License** – see the [LICENSE](./LICENSE) file for details.

---

## 📬 Contact
👩‍💻 **Pushpanjali Yadav**
📧 Email: *05pushpanjali@gmail.com*
🔗 GitHub: [your-github-username](https://github.com/your-github-username)

If you liked this project, don’t forget to ⭐ the repo!
