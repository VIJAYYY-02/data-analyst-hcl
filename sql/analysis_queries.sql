-- Total income, expenses and net savings
SELECT
  SUM(CASE WHEN type='Income' THEN amount ELSE 0 END) AS total_income,
  SUM(CASE WHEN type='Expense' THEN amount ELSE 0 END) AS total_expenses,
  SUM(CASE WHEN type='Income' THEN amount ELSE -amount END) AS net_savings
FROM transactions;

-- Expense by category
SELECT category, SUM(amount) AS total_spent
FROM transactions WHERE type='Expense'
GROUP BY category ORDER BY total_spent DESC;

-- Monthly income and expense report
SELECT substr(date,1,7) AS month,
  SUM(CASE WHEN type='Income' THEN amount ELSE 0 END) AS income,
  SUM(CASE WHEN type='Expense' THEN amount ELSE 0 END) AS expenses
FROM transactions GROUP BY substr(date,1,7) ORDER BY month;

-- Categories above their budget
SELECT t.category, SUM(t.amount) AS spent, b.monthly_limit
FROM transactions t JOIN budgets b ON b.category=t.category
WHERE t.type='Expense'
GROUP BY t.category, b.monthly_limit
HAVING SUM(t.amount) > b.monthly_limit;
