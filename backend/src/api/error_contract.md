# Common API Error Response Contract (Phase 1)

All backend error responses should follow this JSON structure:

```json
{
  "error": {
    "code": "AUTH_INVALID_CREDENTIALS",
    "message": "Invalid username or password.",
    "details": {},
    "requestId": "optional-trace-id"
  }
}
```

## Field Definitions

- `error.code` (string, required): stable machine-readable error code.
- `error.message` (string, required): user-facing summary message.
- `error.details` (object, optional): validation or context metadata.
- `error.requestId` (string, optional): trace identifier for debugging.

## HTTP Status Mapping Guideline

- `400` Bad Request: invalid format or missing required fields
- `401` Unauthorized: authentication required or invalid token/session
- `403` Forbidden: authenticated but operation is not allowed
- `404` Not Found: requested resource does not exist
- `409` Conflict: duplicate or conflicting state
- `422` Unprocessable Entity: semantic validation failure
- `500` Internal Server Error: unexpected server failure

## Initial Error Code Set

- `AUTH_REQUIRED`
- `AUTH_INVALID_CREDENTIALS`
- `AUTH_SESSION_EXPIRED`
- `VALIDATION_ERROR`
- `RESOURCE_NOT_FOUND`
- `RESOURCE_CONFLICT`
- `INTERNAL_ERROR`

