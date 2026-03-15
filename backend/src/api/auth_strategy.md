# Authentication / Session Strategy and Protected Route Policy (Phase 2)

This document defines the **foundation only** for authentication and protected access.
Concrete login/register endpoint implementation is intentionally deferred to Phase 3.

## Goals

- Keep user identity isolated per session/token.
- Ensure TODO and Expense APIs are inaccessible without authentication.
- Keep compatibility with the Phase 1 error contract.

## Session Strategy

## Chosen Baseline

- **Transport**: Bearer token via `Authorization: Bearer <token>` header.
- **Token style (initial policy)**: server-signed token carrying `userId` and expiry.
- **Client storage baseline**: in-memory token holder with optional `localStorage` persistence toggle.

> Why this baseline:
>
> 1. Works cleanly with React + REST API.
> 2. Keeps backend/frontend coupling minimal for early phases.
> 3. Supports later migration to secure cookie sessions if needed.

## Token Claims (Policy)

Required claims/payload fields:

- `sub` or `userId`: authenticated user identifier.
- `iat`: issued-at timestamp.
- `exp`: expiration timestamp.

Optional fields:

- `sessionVersion`: allows forced logout/invalidation.

## Session Lifecycle Rules

1. Login success returns an auth token and expiry metadata.
2. Logout invalidates current client token; backend may optionally maintain denylist in future phase.
3. Expired token maps to `401 AUTH_SESSION_EXPIRED`.
4. Missing token maps to `401 AUTH_REQUIRED`.

## Protected Route Policy (Backend)

Any route touching user-owned resources is protected by default.

Protected domains:

- `/api/todos/**`
- `/api/expenses/**`
- any future endpoint requiring user context

Public domains (for Phase 3 auth feature implementation):

- `/api/auth/register`
- `/api/auth/login`
- `/api/health` (optional)

## Enforcement Order per Request

1. Parse `Authorization` header.
2. Validate token format/signature/expiry.
3. Attach authenticated context to request (e.g., `request.user_id`).
4. Continue to service layer where ownership checks are still required.

## Error Contract Mapping

Reuse Phase 1 contract in `backend/src/api/error_contract.md`:

- Missing token: `AUTH_REQUIRED` (`401`)
- Invalid/expired token: `AUTH_SESSION_EXPIRED` (`401`)
- Authenticated but forbidden action: `FORBIDDEN` (`403`) — can be added to error code list when endpoint handlers are implemented.

## Frontend Protected Route Policy

Frontend route guard is **UX-level only** and never replaces backend authorization.

- Protected pages should verify local auth state before render.
- On `401` from API, clear token and redirect to login route.
- Keep initial fallback simple: redirect unauthenticated user to `/login`.

## Non-Goals for Phase 2

- No login/register page implementation.
- No auth endpoint implementation.
- No TODO/Expense CRUD implementation.
