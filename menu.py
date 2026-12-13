# Menu Selection for Habit Tracker
import sqlite3
from datetime import date , timedelta
from charts import show_check_ins_chart , show_habit_heatmap

def show_menu(connection):
    while True:
        print("1. View Habits\n2. View Check-ins\n3. Check in Today\n4. Current Streak\n5. Showcase Charts\n6. Add Habit\n7. Delete Habit\n8. Today Overiew\n9. Exit")
        choice = input("Choose an option: ").strip()

        #View Habits
        if choice == "1":
            rows = connection.execute("SELECT id, name FROM habit_name ORDER BY id").fetchall()
            print(rows)

        #View Check-ins
        elif choice == "2":
            rows = connection.execute(
                 """
                 SELECT h.name, c.completed_on FROM habit_name AS h
                 JOIN completions AS c ON h.id = c.habit_id
                 ORDER BY c.completed_on
                 """
                 ).fetchall()
            print(rows)

        #Check in for habit
        elif choice == "3":
            rows = connection.execute("SELECT id, name FROM habit_name ORDER BY id").fetchall()
            

            for habit_id, name in rows:
                print(f"{habit_id}. {name}")
            habit_input = input("Which Habit ID did you complete today: ").strip()
            valid_ids = {str(habit_id) for habit_id, name in rows}

            if habit_input not in valid_ids:
                print("Please enter one of the IDs shown.")
                continue 
            
            
            today_date = date.today().isoformat()
            result = connection.execute("""
                    INSERT INTO completions(habit_id, completed_on)
                    VALUES (? , ?)
                    ON CONFLICT(habit_id, completed_on) DO NOTHING 
                    """
                    , (int(habit_input), today_date)
                )
            connection.commit()
                
            if result.rowcount == 1:
                print("Habit was submitted for today :)")
            else:
                print("You already checked in for this habit today.")
        
        #Showcase Current Streak per Habit
        elif choice == "4":
            rows = connection.execute("SELECT id, name FROM habit_name ORDER BY id").fetchall()
            

            for habit_id, name in rows:
                print(f"{habit_id}. {name}")

            habit_input = input("Enter which habit you want to see: ")

            rows = connection.execute(
                "SELECT completed_on FROM completions WHERE habit_id = ?",
                (int(habit_input),)
            ).fetchall()
            completed_dates = {row[0] for row in rows}

            streak = 0 
            day = date.today()
            one_day = timedelta(days=1)

            if day.isoformat() not in completed_dates:
                 day -= one_day
            
            while day.isoformat() in completed_dates:
                 streak += 1
                 day -= one_day

            print(f"Current streak: {streak} day(s)")



        #View Charts 
        elif choice == "5":
            users_input = input("Which Chart would you like to view -> (1) Completed Days per Habits or (2) Calendar Heatmap:").strip()
            
            if users_input == "1": 
                show_check_ins_chart(connection)  
            
            elif users_input == "2":
                rows = connection.execute("SELECT id, name FROM habit_name ORDER BY id").fetchall()
            

                for habit_id, name in rows:
                    print(f"{habit_id}. {name}")
                
                habit_input = input("Which Habit Calendar would you like to view: ").strip()
                valid_ids = {str(habit_id) for habit_id, name in rows}

                if habit_input not in valid_ids:
                    print("Please enter one of the IDs shown.")
                    continue

                show_habit_heatmap(connection, int(habit_input))

            else:
                print("Please choose chart 1 or 2.")

        #Add a new Habit
        elif choice == "6":
            new_habit = input("Enter the name of your new habit: ").strip()

            if not any(char.isalpha() for char in new_habit):
                print("Please enter a habit name containing at least one letter.")
                continue

            if not new_habit:
                print("Please enter a habit name.")
                continue

            result = connection.execute("""      
            INSERT INTO habit_name(name)
            VALUES (?)
            ON CONFLICT(name) DO NOTHING;
            """, (new_habit,)
            )
            connection.commit()

            #Verifies if the habit has been added or not
            if result.rowcount == 1:
                print(f"Added {new_habit}.")
            else:
                print(f"{new_habit} already exists.")

        #Delete a Habit
        elif choice == "7":
            rows = connection.execute("SELECT id, name FROM habit_name ORDER BY id").fetchall()

            for habit_id , name in rows:
                print(f"{habit_id}.{name}")

            delete_habit = input("Which Habit would you like to delete?: ").strip()

            if not delete_habit:
                print("Please enter a habit name.")
                continue
            try:
                result = connection.execute("""
                DELETE FROM habit_name 
                WHERE name=?
                """, (delete_habit,)
                ) 
                connection.commit()

            #Protocol to avoid deleting habits that already hold check-ins
            except sqlite3.IntegrityError:
                connection.rollback()
                print(f"'{delete_habit}' has check-ins and cannot be deleted")
                continue


            if result.rowcount == 1:
                print(f"Deleted {delete_habit}.")
            else:
                print(f"No habit named '{delete_habit}' was found.")

        #Today Overview
        elif choice == "8":
            today = date.today().isoformat()

            rows = connection.execute("""
                  SELECT h.name ,
                            CASE WHEN c.habit_id IS NULL THEN 'Incomplete'
                                 ELSE 'Complete'
                            END AS status
                  FROM habit_name AS h
                  LEFT JOIN completions AS c ON h.id = c.habit_id and c.completed_on = ?
                  ORDER BY h.id
                  """, (today,)).fetchall()
            for name, status in rows:
                print(f"{name} | {status}")

        elif choice == "9":
                return
        else:
                print("Please enter 1, 2, 3, 4, or 5.")
