import { useEffect, useMemo, useState } from 'react'
import ExpensePieChart from '../components/ExpensePieChart'
import { EXPENSE_CATEGORIES, aggregateExpensesByCategory } from '../services/categoryAggregation'

function ExpensesPage({ token, apiBase, parseApiError, setError, setMessage }) {
  const [expenses, setExpenses] = useState([])
  const [loadingExpenses, setLoadingExpenses] = useState(false)
  const [expenseForm, setExpenseForm] = useState({ amount: '', category: 'Food', note: '', expenseDate: '' })
  const [editingExpenseId, setEditingExpenseId] = useState(null)
  const [editForm, setEditForm] = useState({ amount: '', category: 'Food', note: '', expenseDate: '' })

  const chartData = useMemo(() => aggregateExpensesByCategory(expenses), [expenses])

  useEffect(() => {
    if (token) {
      loadExpenses()
    }
  }, [token])

  const loadExpenses = async () => {
    if (!token) return
    setLoadingExpenses(true)
    setError('')
    try {
      const res = await fetch(`${apiBase}/api/expenses`, {
        headers: { Authorization: `Bearer ${token}` },
      })
      const data = await res.json()
      if (!res.ok) {
        setError(parseApiError(data))
        return
      }
      setExpenses(data?.items || [])
    } catch {
      setError('Cannot connect to backend API.')
    } finally {
      setLoadingExpenses(false)
    }
  }

  const onExpenseChange = (event) => {
    const { name, value } = event.target
    setExpenseForm((prev) => ({ ...prev, [name]: value }))
  }

  const onEditExpenseChange = (event) => {
    const { name, value } = event.target
    setEditForm((prev) => ({ ...prev, [name]: value }))
  }

  const handleCreateExpense = async (event) => {
    event.preventDefault()
    setError('')
    setMessage('')

    try {
      const res = await fetch(`${apiBase}/api/expenses`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({
          amount: Number(expenseForm.amount),
          category: expenseForm.category,
          note: expenseForm.note.trim() || null,
          expenseDate: expenseForm.expenseDate.trim(),
        }),
      })
      const data = await res.json()
      if (!res.ok) {
        setError(parseApiError(data))
        return
      }
      setExpenseForm({ amount: '', category: 'Food', note: '', expenseDate: '' })
      setMessage('Expense created.')
      await loadExpenses()
    } catch {
      setError('Cannot connect to backend API.')
    }
  }

  const startEditExpense = (expense) => {
    setEditingExpenseId(expense.id)
    setEditForm({
      amount: String(expense.amount ?? ''),
      category: expense.category || 'Food',
      note: expense.note || '',
      expenseDate: expense.expenseDate || '',
    })
    setError('')
    setMessage('')
  }

  const cancelEditExpense = () => {
    setEditingExpenseId(null)
    setEditForm({ amount: '', category: 'Food', note: '', expenseDate: '' })
  }

  const handleSaveExpenseEdit = async (expense) => {
    setError('')
    setMessage('')
    try {
      const res = await fetch(`${apiBase}/api/expenses/${expense.id}`, {
        method: 'PUT',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({
          amount: Number(editForm.amount),
          category: editForm.category,
          note: editForm.note.trim() || null,
          expenseDate: editForm.expenseDate.trim(),
        }),
      })
      const data = await res.json()
      if (!res.ok) {
        setError(parseApiError(data))
        return
      }
      setMessage('Expense updated.')
      cancelEditExpense()
      await loadExpenses()
    } catch {
      setError('Cannot connect to backend API.')
    }
  }

  const handleDeleteExpense = async (expenseId) => {
    setError('')
    setMessage('')
    try {
      const res = await fetch(`${apiBase}/api/expenses/${expenseId}`, {
        method: 'DELETE',
        headers: { Authorization: `Bearer ${token}` },
      })
      const data = await res.json()
      if (!res.ok) {
        setError(parseApiError(data))
        return
      }
      setMessage('Expense deleted.')
      await loadExpenses()
    } catch {
      setError('Cannot connect to backend API.')
    }
  }

  return (
    <div className="expense-section panel">
      <div className="todo-list-header">
        <strong>My Expenses</strong>
        <button type="button" onClick={loadExpenses} disabled={loadingExpenses}>
          {loadingExpenses ? 'Loading...' : 'Refresh'}
        </button>
      </div>

      <form className="panel expense-create" onSubmit={handleCreateExpense}>
        <label>
          Amount
          <input name="amount" type="number" step="0.01" min="0" value={expenseForm.amount} onChange={onExpenseChange} required />
        </label>
        <label>
          Category
          <select name="category" value={expenseForm.category} onChange={onExpenseChange}>
            {EXPENSE_CATEGORIES.map((category) => (
              <option key={category} value={category}>
                {category}
              </option>
            ))}
          </select>
        </label>
        <label>
          Expense date
          <input name="expenseDate" value={expenseForm.expenseDate} onChange={onExpenseChange} required />
        </label>
        <label>
          Note (optional)
          <input name="note" maxLength={1000} value={expenseForm.note} onChange={onExpenseChange} />
        </label>
        <button type="submit">Create expense</button>
      </form>

      <ExpensePieChart data={chartData} />

      {expenses.length === 0 ? (
        <p className="sub">No expenses yet.</p>
      ) : (
        <ul className="expense-list">
          {expenses.map((expense) => (
            <li key={expense.id} className="todo-item">
              <div className="todo-content">
                {editingExpenseId === expense.id ? (
                  <form
                    className="todo-edit-form"
                    onSubmit={(event) => {
                      event.preventDefault()
                      handleSaveExpenseEdit(expense)
                    }}
                  >
                    <label>
                      Amount
                      <input
                        name="amount"
                        type="number"
                        step="0.01"
                        min="0"
                        value={editForm.amount}
                        onChange={onEditExpenseChange}
                        required
                      />
                    </label>
                    <label>
                      Category
                      <select name="category" value={editForm.category} onChange={onEditExpenseChange}>
                        {EXPENSE_CATEGORIES.map((category) => (
                          <option key={category} value={category}>
                            {category}
                          </option>
                        ))}
                      </select>
                    </label>
                    <label>
                      Expense date
                      <input name="expenseDate" value={editForm.expenseDate} onChange={onEditExpenseChange} required />
                    </label>
                    <label>
                      Note (optional)
                      <input name="note" maxLength={1000} value={editForm.note} onChange={onEditExpenseChange} />
                    </label>
                    <div className="todo-actions todo-edit-actions">
                      <button type="submit">Save</button>
                      <button type="button" onClick={cancelEditExpense}>
                        Cancel
                      </button>
                    </div>
                  </form>
                ) : (
                  <>
                    <p>
                      ${Number(expense.amount).toFixed(2)} - {expense.category}
                    </p>
                    {expense.note ? <small>{expense.note}</small> : null}
                    <small>Date: {expense.expenseDate}</small>
                  </>
                )}
              </div>
              <div className="todo-actions">
                {editingExpenseId === expense.id ? null : (
                  <button type="button" onClick={() => startEditExpense(expense)}>
                    Edit
                  </button>
                )}
                <button type="button" onClick={() => handleDeleteExpense(expense.id)}>
                  Delete
                </button>
              </div>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}

export default ExpensesPage

