import { useEffect, useMemo, useState } from 'react'
import './App.css'

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:5000'
const TOKEN_KEY = 'ai_secretary_token'

function parseApiError(err) {
  if (!err) return 'Unknown error'
  return err?.error?.message || err?.message || 'Request failed'
}

function App() {
  const [mode, setMode] = useState('login')
  const [token, setToken] = useState(() => localStorage.getItem(TOKEN_KEY) || '')
  const [form, setForm] = useState({ username: '', email: '', password: '' })
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')
  const [checkingSession, setCheckingSession] = useState(false)

  const isAuthenticated = useMemo(() => Boolean(token), [token])

  useEffect(() => {
    if (!token) return

    const verifySession = async () => {
      setCheckingSession(true)
      setError('')
      try {
        const res = await fetch(`${API_BASE}/api/auth/session`, {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        })

        if (!res.ok) {
          localStorage.removeItem(TOKEN_KEY)
          setToken('')
          setError('Session expired. Please login again.')
          return
        }
      } catch {
        setError('Cannot connect to backend API.')
      } finally {
        setCheckingSession(false)
      }
    }

    verifySession()
  }, [token])

  const onChange = (event) => {
    const { name, value } = event.target
    setForm((prev) => ({ ...prev, [name]: value }))
  }

  const handleAuth = async (event) => {
    event.preventDefault()
    setError('')
    setMessage('')

    const endpoint = mode === 'register' ? '/api/auth/register' : '/api/auth/login'
    const payload =
      mode === 'register'
        ? {
            username: form.username.trim(),
            email: form.email.trim(),
            password: form.password,
          }
        : {
            email: form.email.trim(),
            password: form.password,
          }

    try {
      const res = await fetch(`${API_BASE}${endpoint}`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
      })

      const data = await res.json()
      if (!res.ok) {
        setError(parseApiError(data))
        return
      }

      if (data?.token) {
        localStorage.setItem(TOKEN_KEY, data.token)
        setToken(data.token)
      }

      setMessage(mode === 'register' ? 'Registration successful.' : 'Login successful.')
      setForm({ username: '', email: '', password: '' })
    } catch {
      setError('Cannot connect to backend API.')
    }
  }

  const handleLogout = async () => {
    setError('')
    setMessage('')
    try {
      await fetch(`${API_BASE}/api/auth/logout`, {
        method: 'POST',
      })
    } finally {
      localStorage.removeItem(TOKEN_KEY)
      setToken('')
      setMessage('Logged out.')
    }
  }

  return (
    <main className="auth-shell">
      <section className="auth-card">
        <h1>AI Secretary Auth</h1>
        <p className="sub">Phase 3 - Secure Account Access</p>

        <p className="api-hint">Backend API: {API_BASE}</p>

        {isAuthenticated ? (
          <div className="panel">
            <p className="success">Authenticated</p>
            <p>Protected session check: {checkingSession ? 'checking...' : 'ok'}</p>
            <button type="button" onClick={handleLogout}>
              Logout
            </button>
          </div>
        ) : (
          <>
            <div className="tabs" role="tablist" aria-label="Authentication mode">
              <button
                type="button"
                className={mode === 'login' ? 'active' : ''}
                onClick={() => setMode('login')}
              >
                Login
              </button>
              <button
                type="button"
                className={mode === 'register' ? 'active' : ''}
                onClick={() => setMode('register')}
              >
                Register
              </button>
            </div>

            <form className="panel" onSubmit={handleAuth}>
              {mode === 'register' && (
                <label>
                  Username
                  <input
                    name="username"
                    value={form.username}
                    onChange={onChange}
                    required
                    autoComplete="username"
                  />
                </label>
              )}

              <label>
                Email
                <input
                  name="email"
                  type="email"
                  value={form.email}
                  onChange={onChange}
                  required
                  autoComplete="email"
                />
              </label>

              <label>
                Password
                <input
                  name="password"
                  type="password"
                  value={form.password}
                  onChange={onChange}
                  required
                  minLength={6}
                  autoComplete={mode === 'register' ? 'new-password' : 'current-password'}
                />
              </label>

              <button type="submit">{mode === 'register' ? 'Create account' : 'Login'}</button>
            </form>
          </>
        )}

        {message ? <p className="success">{message}</p> : null}
        {error ? <p className="error">{error}</p> : null}
      </section>
    </main>
  )
}

export default App
