CREATE TABLE reviews (
  review_id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL,
  created_at TEXT NOT NULL,
  rating INTEGER NOT NULL,
  source TEXT NOT NULL,
  theme TEXT NOT NULL,
  review_text TEXT NOT NULL,
  active_week_2 INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS events (
  event_id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL,
  event_name TEXT NOT NULL,
  event_at TEXT NOT NULL,
  source TEXT NOT NULL,
  variant TEXT
);
