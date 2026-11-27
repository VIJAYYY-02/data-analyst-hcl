import sqlite3
from pathlib import Path
import pandas as pd

DB_PATH = Path(__file__).resolve().parent / "expenses.db"

def connect():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS transactions(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            type TEXT NOT NULL CHECK(type IN ('Income','Expense')),
            category TEXT NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            description TEXT DEFAULT ''
        )""")
        con.execute("""CREATE TABLE IF NOT EXISTS budgets(
            category TEXT PRIMARY KEY,
            monthly_limit REAL NOT NULL CHECK(monthly_limit > 0)
        )""")

def add_transaction(date, kind, category, amount, description=""):
    with connect() as con:
        con.execute("INSERT INTO transactions(date,type,category,amount,description) VALUES(?,?,?,?,?)",
                    (date, kind, category, float(amount), description))

def get_transactions():
    with connect() as con:
        return pd.read_sql_query("SELECT * FROM transactions ORDER BY date DESC, id DESC", con)

def delete_transaction(transaction_id):
    with connect() as con:
        con.execute("DELETE FROM transactions WHERE id=?", (transaction_id,))

def set_budget(category, monthly_limit):
    with connect() as con:
        con.execute("""INSERT INTO budgets(category,monthly_limit) VALUES(?,?)
                    ON CONFLICT(category) DO UPDATE SET monthly_limit=excluded.monthly_limit""",
                    (category, float(monthly_limit)))

def get_budgets():
    with connect() as con:
        return pd.read_sql_query("SELECT category, monthly_limit AS budget FROM budgets", con)
