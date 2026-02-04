CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    language TEXT NOT NULL,
    level TEXT DEFAULT 'A1',
    xp INTEGER DEFAULT 0,
    streak INTEGER DEFAULT 0,
    last_visit DATE
);

CREATE TABLE IF NOT EXISTS daily_tasks (
    user_id INTEGER PRIMARY KEY,
    question TEXT NOT NULL,
    options TEXT NOT NULL,
    correct_index INTEGER NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
