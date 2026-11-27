# Project Report
## Personal Expense Tracker & Budget Analytics Dashboard

**Technology stack:** Python, Pandas, SQLite, Streamlit, Plotly and SQL  
**Project type:** Data analytics and interactive application  
**Repository:** https://github.com/VIJAYYY-02/data-analyst-hcl

## 1. Introduction
Managing personal money requires a clear view of income, daily expenses and savings. This project provides a simple dashboard where users can record transactions, organize spending into categories and compare actual expenses with monthly budgets.

## 2. Problem statement
Manual expense records are difficult to maintain and do not provide immediate insights. Users may lose track of category-wise spending or exceed their intended monthly limits. The application centralizes records and converts them into understandable summaries and charts.

## 3. Objectives
- Record income and expenses with dates and categories.
- Persist records in a local relational database.
- Calculate income, expenses, savings and net balance.
- Analyze category and month-wise spending.
- Set category budgets and identify overspending.
- Import and export transaction data through CSV.

## 4. Technologies
| Technology | Purpose |
|---|---|
| Python | Application logic |
| Pandas | Data cleaning, filtering and aggregation |
| SQLite | Persistent local storage |
| SQL | Database schema and analytical queries |
| Streamlit | Interactive web interface |
| Plotly | Interactive charts |
| GitHub | Version control and project hosting |

## 5. System architecture
The user interacts with the Streamlit interface. The app validates form values and calls database functions. SQLite stores transactions and budgets. Pandas retrieves and analyzes records, and Plotly renders interactive visualizations.

```
User
  |
Streamlit UI (app.py)
  |                 \
Database layer      CSV import/export
(database.py)       |
  |                 |
SQLite tables    Pandas processing (analysis.py)
  |                 |
  +------------ Plotly charts and KPI summaries
```

## 6. Main features
1. Transaction entry: income/expense type, amount, category, date and description.
2. Dashboard: total income, total expenses, net savings and balance.
3. Analysis: category pie chart and monthly income-versus-expense chart.
4. Budgets: monthly category limits and overspending warnings.
5. Data handling: date/category filters, CSV import/export and deletion.

## 7. Database design
**transactions** contains id (primary key), date, type, category, amount and description. A CHECK constraint restricts type to Income or Expense and amount to positive values.

**budgets** contains category (primary key) and monthly_limit. A positive-value constraint protects budget data. The database is created automatically on first launch.

## 8. Python and SQL implementation
The database module centralizes SQLite connections and CRUD operations. The analysis module uses Pandas groupby, merge, date filtering and aggregation. SQL examples demonstrate conditional aggregation, category grouping, monthly reporting and budget-exceeded detection.

## 9. Sample data and findings
The included fictional dataset demonstrates salary and freelance income alongside food, travel, bills, shopping, education, health and entertainment expenses over three months. After importing it, users can inspect the charts and compare categories. Findings depend on the selected date range and any transactions added by the user; no fixed result is claimed.

## 10. Installation and execution
1. Install Python 3.10+.
2. Run `pip install -r requirements.txt`.
3. Run `streamlit run app.py`.
4. Import `data/sample_expenses.csv` from the sidebar to populate the dashboard.
5. Add transactions and budgets, then explore filters and charts.

## 11. Limitations and future scope
This is a local single-user application. Future work could add authentication, recurring transactions, multi-user access, PDF statement generation and cloud deployment. No bank API or external service is used.

## 12. Conclusion
The project demonstrates an end-to-end analytics workflow: data entry, relational storage, Python-based processing, SQL reporting and interactive visualization. It is suitable for demonstrating foundational data analytics and application-development skills in a project review.
