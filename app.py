from flask import Flask, render_template, request, redirect, session, url_for, flash, jsonify
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta

app = Flask(__name__)
app.secret_key = 'your-secret-key'

# --- DB Connection ---
def get_db():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# --- Home Page ---
@app.route('/')
def index():
    logged_in = 'user_id' in session
    username = session.get('username') if logged_in else None

    habits = []
    if logged_in:
        db = get_db()
        habits = db.execute('SELECT * FROM habits WHERE user_id = ?', (session['user_id'],)).fetchall()

    return render_template("index.html", logged_in=logged_in, username=username, habits=habits)

# --- Show Register Page ---
@app.route("/register", methods=["GET"])
def show_register():
    return render_template("register.html", logged_in=False)

# going back to home
@app.route("/back")
def show():
    return render_template("index.html", logged_in=False)

# --- Register User ---
@app.route('/register', methods=['POST'])
def register():
    username = request.form.get('username', '').strip()
    email = request.form.get('email', '').strip()
    password = request.form.get('password', '')

    if not username or not email or not password:
        flash("All fields are required.", "danger")
        return redirect(url_for('show_register'))

    hashed_password = generate_password_hash(password)
    db = get_db()
    try:
        db.execute('INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
                   (username, email, hashed_password))
        db.commit()
        flash("Registration successful! Please log in.", "success")
        return redirect('/')
    except sqlite3.IntegrityError:
        flash("Username or email already exists. Try another one.", "danger")
        return redirect(url_for('show_register'))


# --- Login User ---
@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    db = get_db()
    user = db.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()

    if user and check_password_hash(user['password'], password):
        session['user_id'] = user['id']
        session['username'] = user['username']
        flash("Welcome back!", "success")
    else:
        flash("Invalid credentials. Please try again.", "danger")
    return redirect('/')

# --- Logout User ---
@app.route('/logout')
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect('/')

# --- Add Habit ---
@app.route('/add_habit', methods=['POST'])
def add_habit():
    if 'user_id' not in session:
        return redirect('/')

    habit = request.form['habit']
    target_days = int(request.form.get("target_days"))

    db = get_db()

    # Store date in DD-MM-YYYY format
    from datetime import datetime
    created_at = datetime.now().strftime("%d-%m-%Y")

    db.execute(
        'INSERT INTO habits (user_id, name, created_at, target_days) VALUES (?, ?, ?, ?)',
        (session['user_id'], habit, created_at, target_days)
    )

    db.commit()
    return redirect('/')


# --- Delete Habit ---
@app.route('/delete', methods=['POST'])
def delete():
    if 'user_id' not in session:
        return redirect('/')

    habit_id = request.form['habit_id']
    db = get_db()
    db.execute('DELETE FROM habits WHERE id = ? AND user_id = ?', (habit_id, session['user_id']))
    db.commit()
    return redirect('/')

# --- Dashboard ---


@app.route('/dashboard', methods=['GET'])
def dashboard():
    if 'user_id' not in session:
        return redirect('/')

    logged_in = True
    username = session.get('username')
    user_id = session['user_id']

    db = get_db()
    habits = db.execute('SELECT * FROM habits WHERE user_id = ?', (user_id,)).fetchall()

    today = datetime.now().date()
    today_str = today.strftime("%d-%m-%Y")

    habit_data = []
    for habit in habits:
        habit_id = habit['id']
        habit_name = habit['name']
        created_at_str = habit['created_at']

        # Parse start date (supports both formats)
        start_date = None
        for fmt in ("%Y-%m-%d", "%d-%m-%Y"):
            try:
                start_date = datetime.strptime(created_at_str, fmt).date()
                break
            except (ValueError, TypeError):
                continue
        if not start_date:
            start_date = today

        try:
            target_days = int(habit['target_days'])
        except (TypeError, ValueError):
            target_days = 1

        # Generate calendar days
        calendar_days = [{
            'day': (start_date + timedelta(days=i)).strftime('%a'),
            'date': (start_date + timedelta(days=i)).strftime("%d-%m-%Y")
        } for i in range((today - start_date).days + 1)]

        # Fetch completion history
        history_rows = db.execute(
            'SELECT date FROM completions WHERE habit_id = ? AND user_id = ?',
            (habit_id, user_id)
        ).fetchall()

        # dict for quick lookup (still DD-MM-YYYY for UI), but also convert for JS
        history = {row['date']: True for row in history_rows}

        completions = []
        for row in history_rows:
            d = row['date']
            for fmt in ("%d-%m-%Y", "%Y-%m-%d"):
                try:
                    parsed = datetime.strptime(d, fmt).date()
                    completions.append(parsed.strftime("%Y-%m-%d"))  # ✅ ISO format
                    break
                except ValueError:
                    continue

        completed_days = len(history)
        days_since_start = (today - start_date).days + 1
        expected_days = min(days_since_start, target_days)
        missed_days = max(0, expected_days - completed_days)

        completion_percent = min(
            round((completed_days / target_days) * 100) if target_days else 0,
            100
        )

        completed_today = today_str in history

        habit_data.append({
            'id': habit_id,
            'name': habit_name,
            'history': history,
            'completions': completions,  # ✅ for streak calculation
            'completed_today': completed_today,
            'completed_days': completed_days,
            'missed_days': missed_days,
            'completion_percent': completion_percent,
            'total_days': target_days,
            'target_days': target_days,
            'created_at_display': start_date.strftime("%d-%m-%Y"),
            'calendar_days': calendar_days
        })

    return render_template(
        'dashboard.html',
        habits=habit_data,
        today=today_str,
        today_display=today_str,
        logged_in=logged_in,
        username=username,
        datetime=datetime,
        timedelta=timedelta
    )



# --- Update Habit Completion ---
@app.route('/update_completion', methods=['POST'])
def update_completion():
    if 'user_id' not in session:
        flash("Please log in to update habits.", "warning")
        return redirect('/')

    completed_ids = request.form.getlist('completed_habits')
    user_id = session['user_id']

    # Store in DD-MM-YYYY format
    today_display = datetime.now().strftime("%d-%m-%Y")

    db = get_db()

    # First, clear today's completions for this user
    db.execute(
        'DELETE FROM completions WHERE user_id = ? AND date = ?',
        (user_id, today_display)
    )

    # Then, insert the newly submitted completions
    for habit_id in completed_ids:
        db.execute(
            'INSERT INTO completions (user_id, habit_id, date) VALUES (?, ?, ?)',
            (user_id, habit_id, today_display)
        )

    db.commit()
    flash("Habit completions updated for today.", "success")
    return redirect('/dashboard')

if __name__ == '__main__':
    app.run(debug=True)
