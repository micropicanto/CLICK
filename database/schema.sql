CREATE TABLE IF NOT EXISTS exhibition_status (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    initialized_at TEXT NOT NULL
);
