# Personal Expense Tracker & Budget Analytics Dashboard

A working personal-finance dashboard built with **Python, Pandas, SQLite, Streamlit, Plotly and SQL**. It records income and expenses, persists transactions locally, tracks category budgets and visualizes spending.

## Features
- Add income and expense transactions with date, category and description.
- Persistent SQLite database (data remains after the app closes).
- Income, expenses, savings and net balance KPIs.
- Interactive category spending and monthly comparison charts.
- Date and category filters.
- Monthly category budgets with overspending warnings.
- CSV import and filtered CSV export.
- Delete an incorrect transaction.
- Sample CSV dataset included.

## Project structure
```
Personal-Expense-Tracker/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/sample_expenses.csv
├── database/database.py
├── utils/analysis.py
├── sql/schema.sql
├── sql/analysis_queries.sql
└── docs/Project_Report.md
```

## Run locally
1. Install Python 3.10 or newer.
2. Clone this repository and open its folder.
3. Create and activate a virtual environment (optional but recommended).
4. Install dependencies:
   `pip install -r requirements.txt`
5. Start the dashboard:
   `streamlit run app.py`
6. Open the local URL printed by Streamlit (usually http://localhost:8501).

## Load sample data
Use the CSV uploader in the sidebar and select `data/sample_expenses.csv`. The required columns are `date,type,category,amount`; `description` is optional.

## Database
The SQLite database is created automatically at `database/expenses.db` on first run. It is intentionally excluded from Git because it is a runtime data file. Table definitions and example analytical SQL are in `sql/`.

## Notes
- Currency is displayed in Indian rupees (₹).
- This is a local single-user educational application, not a bank-connected service.
- Sample data is fictional and provided only for demonstration.
- The app does not require API keys or paid services.

## Report
See [Project Report](docs/Project_Report.md) for the problem statement, objectives, architecture, database design, implementation, sample findings and review talking points.

## Repository
https://github.com/VIJAYYY-02/data-analyst-hcl
