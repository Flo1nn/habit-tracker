# Matplot Lib Charts
import matplotlib.pyplot as plt
from calendar import monthrange
from datetime import date
import dayplot as dp


#Bar chart for completed days per habit
def show_check_ins_chart(connection):
    rows = connection.execute("""
        SELECT h.name , COUNT(c.habit_id) AS completed_days
        FROM habit_name AS h
        LEFT JOIN completions AS c ON h.id = c.habit_id
        GROUP BY h.id , h.name
        ORDER BY h.id                      
    """).fetchall()

    habits = [name for name, count in rows]
    completed_days = [count for name , count in rows]

    plt.bar(habits, completed_days)
    plt.title('Completed days per Habit')
    plt.xlabel('Habits')
    plt.ylabel('Completed Days')
    plt.show()

#Calendar Heatmap per habit
def show_habit_heatmap(connection, habit_id):
    today = date.today()
    first_day = today.replace(day=1)
    last_day = today.replace(day=monthrange(today.year, today.month)[1])

    rows = connection.execute(
        """SELECT completed_on
           FROM completions
           WHERE habit_id = ? AND completed_on BETWEEN ? AND ?
           ORDER BY completed_on""",
        (habit_id, first_day.isoformat(), last_day.isoformat())
    ).fetchall()

    if not rows:
        print("No check-ins for this habit this month.")
        return

    dates = [row[0] for row in rows]
    values = [1] * len(dates)

    fig, ax = plt.subplots(figsize=(12, 6))
    dp.calendar(
        dates=dates,
        values=values,
        start_date=first_day,
        end_date=last_day,
        day_kws={"weight":"bold"},
        month_kws={"size": 15, "color":"red"},
        day_x_margin=0.03,
        month_y_margin=0.5,
        cmap="RdGy",
        ax=ax,
    )
    plt.show()
