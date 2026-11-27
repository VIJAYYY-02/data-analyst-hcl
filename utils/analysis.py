import pandas as pd

def filter_transactions(df, start, end, category="All"):
    result = df[(df["date"].dt.date >= start) & (df["date"].dt.date <= end)].copy()
    if category != "All":
        result = result[result["category"] == category]
    return result

def summarize(df):
    income = df.loc[df["type"].str.lower()=="income", "amount"].sum()
    expenses = df.loc[df["type"].str.lower()=="expense", "amount"].sum()
    return {"income":float(income), "expenses":float(expenses),
            "savings":float(income-expenses), "balance":float(income-expenses)}

def category_totals(expenses):
    return expenses.groupby("category", as_index=False)["amount"].sum().sort_values("amount", ascending=False)

def monthly_totals(df):
    if df.empty:
        return pd.DataFrame(columns=["month","income","expenses"])
    work = df.copy()
    work["month"] = work["date"].dt.to_period("M").astype(str)
    work["signed_income"] = work.apply(lambda r: r["amount"] if r["type"].lower()=="income" else 0, axis=1)
    work["signed_expenses"] = work.apply(lambda r: r["amount"] if r["type"].lower()=="expense" else 0, axis=1)
    return work.groupby("month", as_index=False).agg(income=("signed_income","sum"), expenses=("signed_expenses","sum"))

def budget_status(expenses, budgets):
    if expenses.empty or budgets.empty:
        return pd.DataFrame(columns=["category","spent","budget","percent"])
    spent = expenses.groupby("category", as_index=False)["amount"].sum().rename(columns={"amount":"spent"})
    result = spent.merge(budgets, on="category", how="inner")
    result["percent"] = result["spent"] / result["budget"] * 100
    return result
