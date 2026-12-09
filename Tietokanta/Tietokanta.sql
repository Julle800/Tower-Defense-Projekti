CREATE TABLE IF NOT EXISTS pelit (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    pvm TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
    pisteet INTEGER NOT NULL,
    aika_sekuntia INTEGER NOT NULL
);