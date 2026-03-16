# AI Secretary Frontend

React + Vite frontend for the AI Secretary web application.

This frontend provides:

- Authentication UI (register/login/logout)
- TODO management UI (create/list/update/delete)
- Expense management UI (create/list/update/delete)
- Expense category pie chart visualization

## Project Overview

The frontend is a single-page React application that talks to backend REST APIs.

Key runtime behavior:

- Stores auth token in local storage
- Sends `Authorization: Bearer <token>` to protected TODO/expense APIs
- Redirect/UX handling for unauthenticated or expired session states

## Setup Instructions

### 1) Install dependencies

From repository root:

```bash
cd frontend && npm install
```

### 2) Configure backend API base URL

Create `frontend/.env` (or `.env.local`) and set:

```env
VITE_API_BASE_URL=http://127.0.0.1:5000
```

If omitted, the app defaults to `http://127.0.0.1:5000`.

## How to Run Frontend

From repository root:

```bash
cd frontend && npm run dev
```

Default dev URL:

- `http://localhost:5173`

## Feature Description

### Auth

- Register with username/email/password
- Login with email/password
- Logout and clear local token
- Session verification against backend

### TODO

- Create TODO with title/description/due date
- List user-owned TODOs
- Mark done/active
- Edit TODO content
- Delete TODO
- Show empty state when no TODO exists

### Expense Tracking

- Create expense with amount/category/note/date
- List user-owned expenses
- Edit expense
- Delete expense
- Validate categories against supported set:
  - Food
  - Transportation
  - Entertainment
  - Study
  - Other
- Show empty state when no expense exists

### Expense Pie Chart

- Pie chart is rendered from expense API list data
- Category totals are aggregated in frontend
- Zero-expense state is handled without runtime errors
- Expense CRUD remains available while chart is enabled
