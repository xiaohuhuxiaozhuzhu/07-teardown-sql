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

CREATE TABLE IF NOT EXISTS changelog (
  change_id TEXT PRIMARY KEY,
  product TEXT NOT NULL,
  released_at TEXT NOT NULL,
  version TEXT NOT NULL,
  change_type TEXT NOT NULL,
  module TEXT NOT NULL,
  source_url TEXT NOT NULL,
  data_status TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS experiment_events (
  event_id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL,
  variant TEXT NOT NULL,
  event_name TEXT NOT NULL,
  event_at TEXT NOT NULL,
  data_status TEXT NOT NULL
);
