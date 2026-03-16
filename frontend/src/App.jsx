import { useEffect, useMemo, useState } from 'react'
import './App.css'
import ExpensesPage from './pages/ExpensesPage'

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
  const [todoForm, setTodoForm] = useState({ title: '', description: '', dueDate: '' })
  const [editingTodoId, setEditingTodoId] = useState(null)
  const [editForm, setEditForm] = useState({ title: '', description: '', dueDate: '' })
  const [todos, setTodos] = useState([])
  const [loadingTodos, setLoadingTodos] = useState(false)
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
      setTodos([])
      setMessage('Logged out.')
    }
  }

  const loadTodos = async () => {
    if (!token) return
    setLoadingTodos(true)
    setError('')
    try {
      const res = await fetch(`${API_BASE}/api/todos`, {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      })
      const data = await res.json()
      if (!res.ok) {
        setError(parseApiError(data))
        return
      }
      setTodos(data?.items || [])
    } catch {
      setError('Cannot connect to backend API.')
    } finally {
      setLoadingTodos(false)
    }
  }

  const onTodoChange = (event) => {
    const { name, value } = event.target
    setTodoForm((prev) => ({ ...prev, [name]: value }))
  }

  const onEditChange = (event) => {
    const { name, value } = event.target
    setEditForm((prev) => ({ ...prev, [name]: value }))
  }

  const startEditTodo = (todo) => {
    setEditingTodoId(todo.id)
    setEditForm({
      title: todo.title || '',
      description: todo.description || '',
      dueDate: todo.dueDate || '',
    })
    setError('')
    setMessage('')
  }

  const cancelEditTodo = () => {
    setEditingTodoId(null)
    setEditForm({ title: '', description: '', dueDate: '' })
  }

  const handleCreateTodo = async (event) => {
    event.preventDefault()
    setError('')
    setMessage('')

    try {
      const res = await fetch(`${API_BASE}/api/todos`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({
          title: todoForm.title.trim(),
          description: todoForm.description.trim() || null,
          dueDate: todoForm.dueDate.trim() || null,
        }),
      })
      const data = await res.json()
      if (!res.ok) {
        setError(parseApiError(data))
        return
      }
      setTodoForm({ title: '', description: '', dueDate: '' })
      setMessage('Todo created.')
      await loadTodos()
    } catch {
      setError('Cannot connect to backend API.')
    }
  }

  const handleToggleTodo = async (todo) => {
    setError('')
    setMessage('')
    try {
      const res = await fetch(`${API_BASE}/api/todos/${todo.id}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({
          title: todo.title,
          description: todo.description,
          dueDate: todo.dueDate,
          isCompleted: !todo.isCompleted,
        }),
      })
      const data = await res.json()
      if (!res.ok) {
        setError(parseApiError(data))
        return
      }
      setMessage('Todo updated.')
      await loadTodos()
    } catch {
      setError('Cannot connect to backend API.')
    }
  }

  const handleSaveTodoEdit = async (todo) => {
    setError('')
    setMessage('')
    try {
      const res = await fetch(`${API_BASE}/api/todos/${todo.id}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({
          title: editForm.title.trim(),
          description: editForm.description.trim() || null,
          dueDate: editForm.dueDate.trim() || null,
          isCompleted: todo.isCompleted,
        }),
      })
      const data = await res.json()
      if (!res.ok) {
        setError(parseApiError(data))
        return
      }
      setMessage('Todo updated.')
      cancelEditTodo()
      await loadTodos()
    } catch {
      setError('Cannot connect to backend API.')
    }
  }

  const handleDeleteTodo = async (todoId) => {
    setError('')
    setMessage('')
    try {
      const res = await fetch(`${API_BASE}/api/todos/${todoId}`, {
        method: 'DELETE',
        headers: {
          Authorization: `Bearer ${token}`,
        },
      })
      const data = await res.json()
      if (!res.ok) {
        setError(parseApiError(data))
        return
      }
      setMessage('Todo deleted.')
      await loadTodos()
    } catch {
      setError('Cannot connect to backend API.')
    }
  }

  useEffect(() => {
    if (isAuthenticated) {
      loadTodos()
    }
  }, [isAuthenticated])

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
            <form className="panel todo-create" onSubmit={handleCreateTodo}>
              <label>
                Title
                <input
                  name="title"
                  value={todoForm.title}
                  onChange={onTodoChange}
                  required
                  maxLength={200}
                />
              </label>
              <label>
                Description
                <input name="description" value={todoForm.description} onChange={onTodoChange} maxLength={2000} />
              </label>
              <label>
                Due date (optional)
                <input name="dueDate" value={todoForm.dueDate} onChange={onTodoChange} />
              </label>
              <button type="submit">Create todo</button>
            </form>

            <div className="todo-list">
              <div className="todo-list-header">
                <strong>My Todos</strong>
                <button type="button" onClick={loadTodos} disabled={loadingTodos}>
                  {loadingTodos ? 'Loading...' : 'Refresh'}
                </button>
              </div>
              {todos.length === 0 ? (
                <p className="sub">No todos yet.</p>
              ) : (
                <ul>
                  {todos.map((todo) => (
                    <li key={todo.id} className="todo-item">
                      <div className="todo-content">
                        {editingTodoId === todo.id ? (
                          <form
                            className="todo-edit-form"
                            onSubmit={(event) => {
                              event.preventDefault()
                              handleSaveTodoEdit(todo)
                            }}
                          >
                            <label>
                              Title
                              <input
                                name="title"
                                value={editForm.title}
                                onChange={onEditChange}
                                required
                                maxLength={200}
                              />
                            </label>
                            <label>
                              Description
                              <input
                                name="description"
                                value={editForm.description}
                                onChange={onEditChange}
                                maxLength={2000}
                              />
                            </label>
                            <label>
                              Due date (optional)
                              <input name="dueDate" value={editForm.dueDate} onChange={onEditChange} />
                            </label>
                            <div className="todo-actions todo-edit-actions">
                              <button type="submit">Save</button>
                              <button type="button" onClick={cancelEditTodo}>
                                Cancel
                              </button>
                            </div>
                          </form>
                        ) : (
                          <>
                            <p className={todo.isCompleted ? 'todo-done' : ''}>{todo.title}</p>
                            {todo.description ? <small>{todo.description}</small> : null}
                            {todo.dueDate ? <small>Due: {todo.dueDate}</small> : null}
                          </>
                        )}
                      </div>
                      <div className="todo-actions">
                        <button type="button" onClick={() => handleToggleTodo(todo)}>
                          {todo.isCompleted ? 'Mark active' : 'Mark done'}
                        </button>
                        {editingTodoId === todo.id ? null : (
                          <button type="button" onClick={() => startEditTodo(todo)}>
                            Edit
                          </button>
                        )}
                        <button type="button" onClick={() => handleDeleteTodo(todo.id)}>
                          Delete
                        </button>
                      </div>
                    </li>
                  ))}
                </ul>
              )}
            </div>
            <ExpensesPage
              token={token}
              apiBase={API_BASE}
              parseApiError={parseApiError}
              setError={setError}
              setMessage={setMessage}
            />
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
