# Request Validation and Ownership Enforcement Rules (Phase 2)

This document defines cross-cutting service-layer rules for protected resources.
Implementation of concrete CRUD operations is deferred to later phases.

## Scope

- Protected resources: `TodoItem`, `ExpenseRecord`
- Applies to create/read/update/delete service operations
- Works with auth context prepared by API layer (`user_id` from validated token)

## Validation Pipeline (Service Layer)

Every protected request should pass through this order:

1. **Authentication Context Presence**
   - Require `auth_user_id` in service input/context.
   - Missing context => fail with `AUTH_REQUIRED` (`401`).
2. **Payload Shape Validation**
   - Required fields present.
   - Field types correct.
   - Reject unknown critical fields when necessary.
3. **Domain Validation**
   - TODO: title length/content policy.
   - Expense: amount non-negative, category in allowed set.
4. **Ownership Enforcement**
   - Any read/update/delete by ID must include owner filter.
5. **Persistence Operation**
   - Execute query with owner isolation.

## Ownership Rules (Mandatory)

### Rule O1: Owner-scoped collection reads

- List operations must always include `WHERE user_id = :auth_user_id`.

### Rule O2: Owner-scoped single resource access

- Fetch/update/delete by resource ID must include both:
  - resource ID
  - `user_id = :auth_user_id`

### Rule O3: Create operation owner binding

- On create, `user_id` must be set from auth context, not accepted from client payload.

### Rule O4: Forbidden field guard

- Reject payloads that try to set ownership fields directly (`user_id`, internal IDs).

## Validation Rules by Entity

## TodoItem

- `title`: required, string, trimmed, 1..200 chars
- `description`: optional string, max 2000 chars
- `is_completed`: optional boolean for create; boolean required for status update endpoints
- `due_date`: optional ISO date/datetime string

## ExpenseRecord

- `amount`: required number, `>= 0`
- `category`: required one of `Food | Transportation | Entertainment | Study | Other`
- `note`: optional string, max 1000 chars
- `expense_date`: required ISO date/datetime string

## Error Mapping

Follow backend error contract:

- Missing auth context: `AUTH_REQUIRED` (`401`)
- Invalid/expired auth context: `AUTH_SESSION_EXPIRED` (`401`)
- Payload/domain validation failures: `VALIDATION_ERROR` (`422` preferred)
- Resource not found under owner scope: `RESOURCE_NOT_FOUND` (`404`)
- Unique/state conflicts: `RESOURCE_CONFLICT` (`409`)

## Service Interface Pattern (Blueprint)

Input signature recommendation:

```text
serviceMethod({ authUserId, params, payload })
```

Rules:

- `authUserId` required for protected methods
- `params` and `payload` validated before repository call
- repository query always receives `authUserId` for owner scoping

## Security Notes

- Never trust frontend-provided owner identifiers.
- Never run unscoped `SELECT/UPDATE/DELETE` on user-owned tables.
- Keep owner checks in service layer even if API layer already has guards.
