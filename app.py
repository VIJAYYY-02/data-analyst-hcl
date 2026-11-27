import io
import pandas as pd
import plotly.express as px
import streamlit as st
from database.database import init_db, add_transaction, get_transactions, delete_transaction, set_budget, get_budgets
from utils.analysis import summarize, category_totals, monthly_totals, budget_status, filter_transactions

st.set_page_config(page_title="Expense Tracker", page_icon="💰", layout="wide")
init_db()
st.markdown("""<style>
.block-container{padding-top:1.5rem} [data-testid="stMetric"]{background:#f5f7fb;padding:16px;border-radius:12px}
</style>""", unsafe_allow_html=True)
st.title("💰 Personal Expense Tracker")
st.caption("Understand your money. Plan your month. Spend with confidence.")

with st.sidebar:
    st.header("➕ Add transaction")
    with st.form("transaction_form", clear_on_submit=True):
        kind = st.selectbox("Type", ["Expense", "Income"])
        amount = st.number_input("Amount (₹)", min_value=1.0, step=100.0)
        category_options = ["Food", "Travel", "Shopping", "Bills", "Health", "Education", "Entertainment", "Salary", "Freelance", "Other"]
        category = st.selectbox("Category", category_options)
        date = st.date_input("Date")
        note = st.text_input("Description")
        submitted = st.form_submit_button("Save transaction", use_container_width=True)
        if submitted:
            add_transaction(date.isoformat(), kind, category, amount, note.strip())
            st.success("Transaction saved.")
            st.rerun()
    st.divider()
    st.header("📥 Import CSV")
    upload = st.file_uploader("Upload transactions CSV", type=["csv"])
    if upload is not None and st.button("Import rows"):
        data = pd.read_csv(upload)
        required = {"date", "type", "category", "amount"}
        if required.issubset(data.columns):
            for _, row in data.iterrows():
                add_transaction(str(row["date"])[:10], str(row["type"]).title(), str(row["category"]), float(row["amount"]), str(row.get("description", "")))
            st.success(f"Imported {len(data)} rows.")
            st.rerun()
        else:
            st.error("CSV must contain: date, type, category, amount (description is optional).")

st.subheader("📊 Dashboard")
df = get_transactions()
if df.empty:
    st.info("No transactions yet. Add one from the sidebar or load the sample CSV.")
else:
    df["date"] = pd.to_datetime(df["date"])
    min_date, max_date = df["date"].min().date(), df["date"].max().date()
    c1, c2 = st.columns(2)
    start = c1.date_input("From", min_date, min_value=min_date, max_value=max_date)
    end = c2.date_input("To", max_date, min_value=min_date, max_value=max_date)
    categories = ["All"] + sorted(df["category"].unique().tolist())
    selected_category = st.selectbox("Category filter", categories, horizontal=True)
    filtered = filter_transactions(df, start, end, selected_category)
    stats = summarize(filtered)
    m1,m2,m3,m4 = st.columns(4)
    m1.metric("Income", f"₹{stats['income']:,.0f}")
    m2.metric("Expenses", f"₹{stats['expenses']:,.0f}")
    m3.metric("Savings", f"₹{stats['savings']:,.0f}")
    m4.metric("Net balance", f"₹{stats['balance']:,.0f}")
    left,right = st.columns(2)
    expenses = filtered[filtered["type"].str.lower()=="expense"]
    with left:
        st.markdown("#### Spending by category")
        if expenses.empty: st.write("No expenses for this filter.")
        else: st.plotly_chart(px.pie(category_totals(expenses), names="category", values="amount", hole=.45), use_container_width=True)
    with right:
        st.markdown("#### Monthly income vs expenses")
        mt = monthly_totals(filtered)
        if mt.empty: st.write("No monthly data.")
        else: st.plotly_chart(px.bar(mt, x="month", y=["income","expenses"], barmode="group", labels={"value":"Amount (₹)","month":"Month"}), use_container_width=True)
    st.markdown("#### Monthly budgets")
    budgets = get_budgets()
    status = budget_status(expenses, budgets)
    if status.empty: st.caption("Set budgets below to monitor category limits.")
    else:
        for _, row in status.iterrows():
            st.write(f"**{row['category']}** — ₹{row['spent']:,.0f} / ₹{row['budget']:,.0f} ({row['percent']:.0f}%)")
            st.progress(min(float(row["percent"])/100, 1.0))
            if row["spent"] > row["budget"]: st.warning(f"{row['category']} budget exceeded by ₹{row['spent']-row['budget']:,.0f}.")
    st.markdown("#### Transactions")
    display = filtered.sort_values("date", ascending=False).copy()
    display["date"] = display["date"].dt.strftime("%Y-%m-%d")
    st.dataframe(display, use_container_width=True, hide_index=True)
    csv = filtered.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Export filtered CSV", csv, "expense_transactions.csv", "text/csv")
    ids = filtered["id"].tolist()
    if ids:
        chosen = st.selectbox("Delete transaction (ID)", ids)
        if st.button("Delete selected transaction"):
            delete_transaction(int(chosen)); st.rerun()

st.divider()
st.subheader("🎯 Set category budgets")
with st.form("budget_form"):
    b1,b2 = st.columns(2)
    budget_category = b1.selectbox("Budget category", ["Food","Travel","Shopping","Bills","Health","Education","Entertainment","Other"])
    budget_amount = b2.number_input("Monthly limit (₹)", min_value=1.0, step=500.0)
    if st.form_submit_button("Save budget"):
        set_budget(budget_category, budget_amount)
        st.success("Budget saved."); st.rerun()
