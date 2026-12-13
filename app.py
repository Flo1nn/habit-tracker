from datetime import date
from pathlib import Path
import sqlite3

from flask import Flask, render_template

app = Flask(__name__)
db_path = Path(__file__).with_name("habit_tracker.db")


@app.get("/")
def home():
    return render_template("home.html")


@app.get('/overview')
def today_overview():
    today = date.today().isoformat()
    connection = sqlite3.connect(db_path)

    try:
        habits = connection.execute("""
            SELECT h.name,
                   CASE WHEN c.habit_id IS NULL THEN 'Incomplete'
                        ELSE 'Complete'
                   END AS status
            FROM habit_name AS h
            LEFT JOIN completions AS c
                ON c.habit_id = h.id AND c.completed_on = ?
            ORDER BY h.id
        """, (today,)).fetchall()
    finally:
        connection.close()

    return render_template("overview.html", habits=habits, today=today)


@app.get('/current-streak')
def current_streak():
    today = date.today().isoformat()
    connection = sqlite3.connect(db_path)

    try:
