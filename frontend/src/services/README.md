# Frontend Service Error Handling (Phase 1)

This directory includes a baseline API error handling approach.

## Backend Contract Dependency

Frontend expects backend errors to follow the contract documented in:

- `backend/src/api/error_contract.md`

## Usage Pattern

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

