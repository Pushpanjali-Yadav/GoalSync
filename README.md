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

- [About the Project](#-about-the-project)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Live Demo](#-live-demo)
- [Installation](#-installation-for-developers--cs50-staff)
- [Usage](#-usage)
- [Screenshots](#-screenshots)
- [Contributing](#-contributing)
- [License](#-license)
- [Contact](#-contact)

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

```

## 🌐 Live Demo

Check out the live version of the **Habit Heatmap Tracker** here:  
👉 [Habit Heatmap Tracker](https://"  URL WHEN I HOSTED IT WILL SHOW HERE")

*(I Replace the above link with My actual deployed URL — Render, Railway, when I hosted it.)*

---


## ⚡ Installation (For Developers / CS50 Staff)

If you want to run the project locally, follow these steps:

1. **Clone the repository**
   ```bash
   git clone https://github.com/Pushpanjali-Yadav/GoalSync.git
   cd GoalSync
   ```

2. **Create and activate a virtual environment**
```bash
python -m venv venv
# On macOS/Linux
source venv/bin/activate
# On Windows
venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up the database**

By default, the app uses SQLite.

The database file database.db will be created automatically the first time you run the app.

5. **Run the Flask application**
```bash
flask run
```
**Or**

```bash
python app.py
```
---

## 🎯 Usage

Once **GoalSync** is installed or opened in the browser, you can use it as follows:

1. **Register / Login**
   - Create a new account or log in with existing credentials.
   - Passwords are securely hashed for security.

2. **Add Habits with Targets**
   - Add daily habits (e.g., Exercise, Reading, Meditation) along with *target days*.
   - Manage multiple habits easily from the dashboard.

3. **Track Daily Progress**
   - Mark habits as *completed* or leave them blank (*no color = not completed*).
   - Different colors represent progress levels:
     - ✅ Green → Completed  
     - 🟡 Yellow → Partial progress (if applicable)  
     - 🔴 Red → Missed  

4. **Heatmap Dashboard**
   - A **calendar-based heatmap** visually tracks your consistency.
   - Colors change based on completion for each day.
   - Easy to identify streaks and missed days.

5. **Streak Tracking**
   - Displays both your **current streak** and **highest streak** for each habit.
   - Helps you stay motivated and aim for longer streaks.

6. **Streak Reminders**
   - Automatic email reminders are sent if you miss a habit for **3 consecutive days** (via cron job + email service).

7. **Visual Insights**
   - Pie charts and progress metrics provide a snapshot of your overall habit journey.
   - See how close you are to reaching your target days for each habit.

---

📌 Example workflow:
- Register → Add "Morning Walk" habit → Mark completed daily → Check heatmap for streaks.

## 🖼 Screenshots

### 1. Homepage / Landing Page
![Homepage](SS/S1E.png)
*Clean and simple landing page introducing the Habit Heatmap Tracker.*

---

### 2. User Registration & Login
![Register](SS/s2.jpg)

![Register](SS/s3.jpg)
*Secure user registration and login system with hashed passwords.*

---

### 4. Add & Manage Habits
![Add Habits](SS/S4.jpg)
*Easily add new habits and track them over time.*

---

### 3. Dashboard – Heatmap View
![Dashboard](SS/S3.png)

![Dashboard](SS/SLE.png)
*Colorful heatmap visualization showing daily habit progress.*

---

### 2. User  Login
![Register](SS/sE3.jpg)
*Secure user registration and login system with hashed passwords.*

---

### Email Reminder Notification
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
🔗 GitHub: [Pushpanjali Yadav](https://github.com/Pushpanjali-Yadav)

If you liked this project, don’t forget to ⭐ the repo!
