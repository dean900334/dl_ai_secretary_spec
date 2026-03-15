const TOKEN_KEY = 'ai_secretary_auth_token';

let inMemoryToken = null;

export function getAuthToken() {
  if (inMemoryToken) {
    return inMemoryToken;
  }

  try {
    const stored = window.localStorage.getItem(TOKEN_KEY);
    if (stored) {
      inMemoryToken = stored;
      return stored;
    }
  } catch (_error) {
    // localStorage may be unavailable in some environments.
  }

  return null;
}

export function setAuthToken(token, { persist = true } = {}) {
  inMemoryToken = token || null;

  if (!persist) {
    return;
  }

  try {
    if (token) {
      window.localStorage.setItem(TOKEN_KEY, token);
    } else {
      window.localStorage.removeItem(TOKEN_KEY);
    }
  } catch (_error) {
    // Ignore persistence failures and keep in-memory fallback.
  }
}

export function clearAuthToken() {
  inMemoryToken = null;

  try {
    window.localStorage.removeItem(TOKEN_KEY);
  } catch (_error) {
    // Ignore storage clear failure.
  }
}

export function hasAuthToken() {
  return Boolean(getAuthToken());
}

export function buildAuthHeader(token = getAuthToken()) {
  if (!token) {
    return {};
  }

  return {
    Authorization: `Bearer ${token}`,
  };
}

