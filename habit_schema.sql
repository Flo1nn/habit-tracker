-- Habit Schema -- 

CREATE TABLE IF NOT EXISTS habit_name (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS completions (
    habit_id INTEGER NOT NULL REFERENCES habit_name(id),
    completed_on TEXT NOT NULL,
    PRIMARY KEY (habit_id, completed_on)
);

INSERT INTO habit_name(name)
VALUES ('Gym'), ('Read book'), ('Study')
ON CONFLICT(name) DO NOTHING;


INSERT INTO completions(habit_id, completed_on)
VALUES (1, '2026-12-11') , (1,'2026-12-10'), (1,'2026-12-09')
ON CONFLICT(habit_id, completed_on) DO NOTHING;