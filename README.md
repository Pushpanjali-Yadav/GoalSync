# ⏱️ GoalSync – Habit Heatmap Tracker With Target Days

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
- [Design Choices](#-Design-Choices)
- [Live Demo](#-live-demo)
- [Installation](#-installation-for-developers--cs50-staff)
- [Usage](#-usage)
- [Screenshots](#-screenshots)
- [Future Improvements](#-Future-Improvements)
- [Contributing](#-contributing)
- [Reflections](#-Reflections)
- [Contact](#-contact)

---

## 📖 About the Project

GoalSync (Habit Heatmap Tracker) is a web application built as my CS50 Final Project. The project helps users build positive routines and stay consistent by providing an interactive calendar-style dashboard. Habits are tracked daily, with completions highlighted using a colorful heatmap, making it easy to visualize progress and streaks over time.

The core idea behind GoalSync is to make habit tracking both engaging and motivating. Traditional to-do apps only provide lists, but GoalSync adds a visual element: the more consistently you complete a habit, the stronger your heatmap becomes. This reinforces positive behavior through visual progress.

In addition to habit tracking, the project includes features like habit streaks, habit completion statistics (pie chart visualization), a calendar view, and automated email reminders for missed habits.

This project reflects my learning journey throughout CS50x, where I applied concepts of Python, Flask, HTML, CSS, JavaScript, SQL, and Git into a real-world application.

---

## 🚀 Features

- ✅ User registration & login (secure authentication)  
- ✅ User Registration & Login (with secure password hashing)
- ✅ Add & Manage Habits (create daily habits to track)
- ✅ Interactive Heatmap to visualize daily completion
- ✅ Streak Tracking to motivate consistency
- ✅ Calendar View of all past habits
- ✅ Pie Chart Statistics showing completed vs missed tasks
- ✅ Email Reminders if a user misses a habit for 3 consecutive days
- ✅ SQLite Database Integration (auto-created on first run)
- ✅ Mobile-Responsive Frontend (Bootstrap + custom CSS)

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
├── SS/                   # Screenshots of application
│
├── templates/            # HTML templates
│   ├── layout.html
│   ├── index.html
│   ├── register.html
│   └── dashboard.html
│
├── static/               # CSS, JavaScript, images
│   ├── images/            # It contains all imoge and images
│   ├── style.css 
│   └── heatmap.js
│
├── README.md             # Project documentation
└── requirements.txt      # Dependencies

```

## 💡 Design Choices

### When designing GoalSync, I had to make several important decisions:

### 1. Database Choice

I chose SQLite because it is lightweight and integrates seamlessly with Flask. It also removes the need for external setup, which is convenient for local testing and grading. For future scalability, migrating to PostgreSQL or MySQL would be straightforward.

### 2. Frontend Framework

Instead of building everything from scratch, I used Bootstrap to ensure responsiveness across devices. This decision allowed me to focus more on functionality rather than raw CSS design.

### 3. Habit Visualization

For tracking, I debated between bar charts and a calendar heatmap. I settled on the GitHub-style heatmap because it conveys streaks and consistency more effectively than a traditional chart.

### 4. Email Reminder Logic 

I implemented a cron-like system (daily_reminder.py) that checks every day whether a user has missed habits for 3 days in a row. If true, send_email.py dispatches an alert. This balances motivation without overwhelming users with daily notifications.

### 5. User Authentication

I implemented Flask sessions and Werkzeug password hashing for secure authentication. While OAuth (Google login, etc.) was considered, I chose the simpler username-password model for CS50 scope.

---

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
![Add Habits](SS/S4.png)
*Easily add new habits and track them over time.*

---

### 3. Dashboard – Heatmap View
![Dashboard](SS/S3.png)

---

### 2. Task Complition visualization

![Dashboard](SS/SLE.png)
*Colorful heatmap Progress bar showing daily habit progress and heighest sticks as well as current stick.*

---

### Email Reminder Notification
![Email Reminder](SS/f.png)
*Automated email reminder if habits are missed for 3 consecutive days.*

---

## 📊 Future Improvements

- Add weekly/monthly habit reports (PDF export).

- Implement social features (compare progress with friends).

- Add dark mode toggle.

- Deploy on a production cloud service with PostgreSQL.

--- 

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

## 📜 Reflections

*Building GoalSync was not only about writing code but also about applying design thinking. I initially underestimated the complexity of maintaining a calendar heatmap synced with a database, but solving that taught me how to bridge frontend and backend data flow effectively.*

### I’m especially proud of:

- The heatmap implementation that dynamically updates based on user input.

- The email reminder system, which required integrating Python scripts with scheduled tasks.

- Writing clean, modular code (splitting logic into app.py, daily_reminder.py, and send_email.py).

 *This project represents my capstone in CS50x and showcases the combination of programming, database management, and web development skills I have learned.*

---

## 📬 Contact
👩‍💻**Name:  Pushpanjali Yadav**

[![Email](https://img.shields.io/badge/Email-D14836?style=flat&logo=gmail&logoColor=white)](05pushpanjali@gmail.com) 05pushpanjali@gmail.com

[![GitHub](https://img.shields.io/badge/-GitHub-181717?style=flat&logo=github&logoColor=white)](https://github.com/Pushpanjali-Yadav) [Pushpanjali Yadav](https://github.com/Pushpanjali-Yadav)


[![LinkedIn](https://img.shields.io/badge/-LinkedIn-0A66C2?style=flat&logo=linkedin&logoColor=white)]((https://www.linkedin.com/in/pushpanjali-yadav-375a172b8/))
[Pushpanjali Yadav](https://www.linkedin.com/in/pushpanjali-yadav-375a172b8/)

## If you liked this project, don’t forget to ⭐ the repo!
