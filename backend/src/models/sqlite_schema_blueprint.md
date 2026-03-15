# SQLite Schema Blueprint (Phase 2)

This blueprint defines persistence structure for:

- `User`
- `TodoItem`
- `ExpenseRecord`

It is a design artifact for Phase 2 foundations only (no CRUD implementation yet).

## Conventions

- Database: SQLite
- Primary keys: `INTEGER PRIMARY KEY AUTOINCREMENT`
- Timestamps: ISO-8601 UTC string (`TEXT`) for portability in student project scope
- Ownership: all user-owned tables include `user_id` FK

## Table: `users`

| Column | Type | Required | Constraints | Notes |
|---|---|---|---|---|
| id | INTEGER | yes | PK AUTOINCREMENT | Internal identity |
| username | TEXT | yes | UNIQUE, NOT NULL | Login identifier |
| email | TEXT | yes | UNIQUE, NOT NULL | Contact/login candidate |
| password_hash | TEXT | yes | NOT NULL | Never store raw password |
| created_at | TEXT | yes | NOT NULL | UTC ISO-8601 |
| updated_at | TEXT | yes | NOT NULL | UTC ISO-8601 |

Indexes:

- `idx_users_username` on `(username)` unique
- `idx_users_email` on `(email)` unique

## Table: `todo_items`

| Column | Type | Required | Constraints | Notes |
|---|---|---|---|---|
| id | INTEGER | yes | PK AUTOINCREMENT | Todo identity |
| user_id | INTEGER | yes | FK -> users.id, NOT NULL | Owner |
| title | TEXT | yes | NOT NULL | Short task title |
| description | TEXT | no | nullable | Optional detail |
| is_completed | INTEGER | yes | NOT NULL DEFAULT 0 | Boolean 0/1 |
| due_date | TEXT | no | nullable | ISO date/datetime |
| created_at | TEXT | yes | NOT NULL | UTC ISO-8601 |
| updated_at | TEXT | yes | NOT NULL | UTC ISO-8601 |

Indexes:

- `idx_todo_items_user_id` on `(user_id)`
- `idx_todo_items_user_completed` on `(user_id, is_completed)`

## Table: `expense_records`

| Column | Type | Required | Constraints | Notes |
|---|---|---|---|---|
| id | INTEGER | yes | PK AUTOINCREMENT | Expense identity |
| user_id | INTEGER | yes | FK -> users.id, NOT NULL | Owner |
| amount | REAL | yes | NOT NULL, CHECK(amount >= 0) | Expense amount |
| category | TEXT | yes | NOT NULL, CHECK IN allowed set | Food/Transportation/Entertainment/Study/Other |
| note | TEXT | no | nullable | Optional note |
| expense_date | TEXT | yes | NOT NULL | Expense date/time |
| created_at | TEXT | yes | NOT NULL | UTC ISO-8601 |
| updated_at | TEXT | yes | NOT NULL | UTC ISO-8601 |

Indexes:

- `idx_expense_records_user_id` on `(user_id)`
- `idx_expense_records_user_date` on `(user_id, expense_date DESC)`
- `idx_expense_records_user_category` on `(user_id, category)`

## Ownership + Integrity Rules

1. `todo_items.user_id` and `expense_records.user_id` must reference existing `users.id`.
2. Read/update/delete queries for user-owned tables must always filter by both `id` and `user_id`.
3. No cross-user joins without explicit admin use case (not in current scope).

## Suggested SQLite DDL (Reference)

```sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  username TEXT NOT NULL UNIQUE,
  email TEXT NOT NULL UNIQUE,
  password_hash TEXT NOT NULL,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS todo_items (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL,
  title TEXT NOT NULL,
  description TEXT,
  is_completed INTEGER NOT NULL DEFAULT 0,
  due_date TEXT,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL,
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS expense_records (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL,
  amount REAL NOT NULL CHECK(amount >= 0),
  category TEXT NOT NULL CHECK (category IN ('Food', 'Transportation', 'Entertainment', 'Study', 'Other')),
  note TEXT,
  expense_date TEXT NOT NULL,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL,
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_todo_items_user_id ON todo_items(user_id);
CREATE INDEX IF NOT EXISTS idx_todo_items_user_completed ON todo_items(user_id, is_completed);

CREATE INDEX IF NOT EXISTS idx_expense_records_user_id ON expense_records(user_id);
CREATE INDEX IF NOT EXISTS idx_expense_records_user_date ON expense_records(user_id, expense_date DESC);
CREATE INDEX IF NOT EXISTS idx_expense_records_user_category ON expense_records(user_id, category);
```

## Migration Notes (for later phases)

- If adding refresh-token tables later, keep auth/session tables isolated from business tables.
- If switching to SQLAlchemy models, preserve the same constraint semantics and index intent.
