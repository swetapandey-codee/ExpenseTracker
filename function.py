import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# 1️⃣ Create Table (if not exists)
# -----------------------------
def create_table():
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT,
            category TEXT,
            amount REAL,
            description TEXT
        )
    """)
    conn.commit()
    conn.close()


# -----------------------------
# 2️⃣ Add Expense Function
# -----------------------------
def add_expense(date, category, amount, description):
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)",
                (date, category, amount, description))
    conn.commit()
    conn.close()


# -----------------------------
# 3️⃣ Fetch All Expenses
# -----------------------------
def fetch_expenses():
    conn = sqlite3.connect("database.db")
    df = pd.read_sql_query("SELECT * FROM expenses", conn)
    conn.close()
    return df


# -----------------------------
# 4️⃣ Delete an Expense (optional)
# -----------------------------
def delete_expense(expense_id):
    conn = sqlite3.connect("database.db")
    cur = conn.cursor()
    cur.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit()
    conn.close()


# -----------------------------
# 5️⃣ Show Expense Chart (Pie Chart)
# -----------------------------
def show_expense_chart():
    df = fetch_expenses()
    if df.empty:
        print("\n⚠️ No expenses found! Add some first.")
        return

    grouped = df.groupby("category")["amount"].sum()
    plt.figure(figsize=(6,6))
    grouped.plot(kind="pie", autopct='%1.1f%%', startangle=90)
    plt.title("💸 Spending by Category")
    plt.ylabel("")
    plt.show()


# -----------------------------
# 6️⃣ Show Summary (Total spent)
# -----------------------------
def show_summary():
    df = fetch_expenses()
    if df.empty:
        print("\n⚠️ No expenses found!")
        return
    total = df["amount"].sum()
    print(f"\n💰 Total Spent: ₹{total:.2f}")
    print("Category-wise Breakdown:")
    print(df.groupby("category")["amount"].sum())
