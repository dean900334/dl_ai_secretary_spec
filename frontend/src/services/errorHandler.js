/**
 * Normalize backend API errors to a single frontend-friendly shape.
 * Phase 1 utility only; concrete story integrations happen in later phases.
 */
export function normalizeApiError(error) {
  const fallback = {
    code: 'INTERNAL_ERROR',
    message: 'Something went wrong. Please try again.',
    details: {},
    requestId: undefined,
    status: undefined,
  };

  const response = error?.response;
  const payload = response?.data?.error;

  if (!payload) {
    return {
      ...fallback,
      status: response?.status,
    };
  }

  return {
    code: payload.code || fallback.code,
    message: payload.message || fallback.message,
    details: payload.details || {},
    requestId: payload.requestId,
    status: response?.status,
  };
}

export function toUserMessage(normalizedError) {
  switch (normalizedError.code) {
    case 'AUTH_REQUIRED':
      return 'Please log in to continue.';
    case 'AUTH_INVALID_CREDENTIALS':
      return 'Invalid credentials. Please try again.';
    case 'VALIDATION_ERROR':
      return 'Please check your input and try again.';
    default:
      return normalizedError.message;
  }
}

