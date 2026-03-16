export const EXPENSE_CATEGORIES = ['Food', 'Transportation', 'Entertainment', 'Study', 'Other']

export function aggregateExpensesByCategory(expenses = []) {
  const totals = EXPENSE_CATEGORIES.reduce((acc, category) => {
    acc[category] = 0
    return acc
  }, {})

  for (const item of expenses) {
    const category = EXPENSE_CATEGORIES.includes(item?.category) ? item.category : 'Other'
    const amount = Number(item?.amount || 0)
    if (!Number.isNaN(amount) && amount >= 0) {
      totals[category] += amount
    }
  }

  return EXPENSE_CATEGORIES.map((category) => ({
    category,
    amount: Number(totals[category].toFixed(2)),
  }))
}

