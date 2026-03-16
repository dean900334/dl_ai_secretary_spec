function ExpensePieChart({ data = [] }) {
  const total = data.reduce((sum, item) => sum + Number(item.amount || 0), 0)

  if (total <= 0) {
    return (
      <div className="expense-chart-wrap">
        <div className="expense-chart-empty" aria-label="No expense data" />
        <p className="sub">No expense data for chart.</p>
      </div>
    )
  }

  const palette = {
    Food: '#22c55e',
    Transportation: '#3b82f6',
    Entertainment: '#f59e0b',
    Study: '#8b5cf6',
    Other: '#6b7280',
  }

  let current = 0
  const segments = data
    .filter((item) => Number(item.amount || 0) > 0)
    .map((item) => {
      const percent = (item.amount / total) * 100
      const start = current
      const end = current + percent
      current = end
      return `${palette[item.category] || palette.Other} ${start}% ${end}%`
    })

  const chartStyle = {
    background: `conic-gradient(${segments.join(', ')})`,
  }

  return (
    <div className="expense-chart-wrap">
      <div className="expense-chart" style={chartStyle} aria-label="Expense category pie chart" />
      <ul className="expense-legend">
        {data.map((item) => (
          <li key={item.category}>
            <span className="legend-dot" style={{ backgroundColor: palette[item.category] || palette.Other }} />
            <span>{item.category}</span>
            <strong>${Number(item.amount || 0).toFixed(2)}</strong>
          </li>
        ))}
      </ul>
    </div>
  )
}

export default ExpensePieChart

