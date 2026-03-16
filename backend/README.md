# AI Secretary Backend

Flask + SQLite backend for the AI Secretary web application. This backend provides:

- Authentication APIs (register, login, logout, session check)
- Protected TODO CRUD APIs
- Protected Expense CRUD APIs
- Data persistence in SQLite

## Project Overview

The backend is organized using a simple layered structure:

- `src/api/`: route handlers and HTTP error mapping
- `src/services/`: business logic and validation
- `src/models/`: SQLite persistence

Main entrypoint is `app.py`, which creates the Flask app and registers API blueprints.

## Setup Instructions

### 1) Create Python environment (recommended)

```bash
python -m venv .venv
```

Activate it:

- Windows (cmd):

```bash
.venv\Scripts\activate
```

### 2) Install dependencies

From repository root:

```bash
pip install -r requirements_back.txt
```

### 3) Configure environment variables

Use `.env.example` as template and create `backend/.env`:

```env
SECRET_KEY=replace-with-local-dev-secret
AUTH_TOKEN_TTL_SECONDS=3600
FRONTEND_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```

Notes:

- Keep secrets in local `backend/.env` only.
- Do not hardcode credentials in source code.

## How to Run Backend

From repository root:

```bash
python backend/app.py
```

Default local URL:

- `http://127.0.0.1:5000`

Health check:

- `GET /api/health`

## Feature Description

### Auth

- `POST /api/auth/register`
- `POST /api/auth/login`
- `POST /api/auth/logout`
- `GET /api/auth/session`

Login/register returns a bearer token. Protected APIs require:

`Authorization: Bearer <token>`

### TODO

Protected TODO endpoints under `/api/todos` support create/list/update/delete and owner isolation.

### Expense Tracking

Protected expense endpoints under `/api/expenses` support create/list/update/delete.

Supported categories:

- Food
- Transportation
- Entertainment
- Study
- Other

### Expense Pie Chart (Frontend-driven)

Pie chart data is derived on frontend from expense list API responses. Backend remains CRUD-focused and does not provide chart-specific endpoints.

