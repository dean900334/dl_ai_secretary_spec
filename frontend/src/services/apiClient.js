import { buildAuthHeader, clearAuthToken } from './authClient';
import { normalizeApiError } from './errorHandler';

const DEFAULT_TIMEOUT_MS = 10000;

function normalizeBaseUrl() {
  const raw = import.meta?.env?.VITE_API_BASE_URL || '';
  return raw.replace(/\/$/, '');
}

function buildUrl(path) {
  const baseUrl = normalizeBaseUrl();
  if (!path.startsWith('/')) {
    throw new Error('API path must start with "/".');
  }

  return `${baseUrl}${path}`;
}

export async function apiRequest(path, options = {}) {
  const {
    method = 'GET',
    headers = {},
    body,
    withAuth = true,
    timeoutMs = DEFAULT_TIMEOUT_MS,
  } = options;

  const finalHeaders = {
    'Content-Type': 'application/json',
    ...(withAuth ? buildAuthHeader() : {}),
    ...headers,
  };

  const controller = new AbortController();
  const timeoutId = window.setTimeout(() => controller.abort(), timeoutMs);

  try {
    const response = await fetch(buildUrl(path), {
      method,
      headers: finalHeaders,
      body: body === undefined ? undefined : JSON.stringify(body),
      signal: controller.signal,
    });

    const isJson = response.headers.get('content-type')?.includes('application/json');
    const payload = isJson ? await response.json() : null;

    if (!response.ok) {
      const error = new Error('API request failed');
      error.response = {
        status: response.status,
        data: payload,
      };

      const normalized = normalizeApiError(error);
      if (normalized.code === 'AUTH_REQUIRED' || normalized.code === 'AUTH_SESSION_EXPIRED') {
        clearAuthToken();
      }

      throw error;
    }

    return payload;
  } finally {
    window.clearTimeout(timeoutId);
  }
}

