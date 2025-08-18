CREATE TABLE IF NOT EXISTS books (
  book_id    INTEGER PRIMARY KEY AUTOINCREMENT,
  isbn       TEXT UNIQUE,
  title      TEXT NOT NULL,
  author     TEXT,
  total_copies INTEGER NOT NULL DEFAULT 1,
  available_copies INTEGER NOT NULL DEFAULT 1,
  added_date TEXT DEFAULT (DATE('now'))
);

CREATE TABLE IF NOT EXISTS members (
  member_id  INTEGER PRIMARY KEY AUTOINCREMENT,
  name       TEXT NOT NULL,
  email      TEXT UNIQUE,
  phone      TEXT,
  join_date  TEXT DEFAULT (DATE('now'))
);

CREATE TABLE IF NOT EXISTS transactions (
  transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
  member_id  INTEGER NOT NULL,
  book_id    INTEGER NOT NULL,
  borrow_date TEXT NOT NULL,
  due_date    TEXT NOT NULL,
  return_date TEXT,
  FOREIGN KEY (member_id) REFERENCES members(member_id),
  FOREIGN KEY (book_id) REFERENCES books(book_id)
);
