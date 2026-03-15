# Frontend Service Foundation (Phase 1 + Phase 2)

This directory includes the baseline API handling and Phase 2 auth-aware client foundation.

## Backend Contract Dependency

Frontend expects backend errors to follow the contract documented in:

- `backend/src/api/error_contract.md`

## Error Handling Usage Pattern

1. Catch API client errors in service or page layer.
2. Call `normalizeApiError(error)` to convert into stable shape.
3. Convert to display text with `toUserMessage(normalizedError)`.
4. Use `normalizedError.code` for conditional UX logic when needed.

## Minimal Example

```js
import { normalizeApiError, toUserMessage } from './errorHandler';

try {
  // await apiCall();
} catch (error) {
  const normalized = normalizeApiError(error);
  const message = toUserMessage(normalized);
  console.error(normalized.code, normalized.requestId, message);
}
```

## API Client Abstraction (Phase 2)

Core modules:

- `authClient.js`: token storage/access helpers.
- `apiClient.js`: shared request helper with auth header propagation.

Policy summary:

1. Services call `apiRequest(path, options)` instead of raw `fetch`.
2. `apiRequest` injects `Authorization: Bearer <token>` by default.
3. Public endpoints can disable auth propagation with `withAuth: false`.
4. On `AUTH_REQUIRED` or `AUTH_SESSION_EXPIRED`, token is cleared.

## Minimal Phase 2 Example

```js
import { apiRequest, setAuthToken } from './index';

async function login(credentials) {
  const data = await apiRequest('/api/auth/login', {
    method: 'POST',
    body: credentials,
    withAuth: false,
  });

  if (data?.token) {
    setAuthToken(data.token);
  }

  return data;
}

async function fetchProtectedTodos() {
  return apiRequest('/api/todos');
}
```

