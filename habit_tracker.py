import sqlite3
from menu import show_menu

#Opening the Schema File
with open("habit_schema.sql") as file:
    habit_schema = file.read()

#Connection to the database 
connection = sqlite3.connect("habit_tracker.db")

    #Enforces foreign keys on the connection -> completion must reference habit id that exists
connection.execute("PRAGMA foreign_keys = ON")

#Runs sql -> create any missing tables and insert starter habits
connection.executescript(habit_schema)


#Requests for the database's table names in alpha order -> stored in tables
tables = connection.execute(
    "SELECT name FROM sqlite_schema WHERE type = 'table' ORDER BY name").fetchall()

#Showcases the table
show_menu(connection)

connection.close()