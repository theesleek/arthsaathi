import pandas as pd
import random
from datetime import datetime, timedelta

def generate_merchant_data():
    random.seed(42)
    categories = [
        "Grocery Sale", "Electricity Bill", "Rent", "Supplier Payment",
        "Customer Payment", "GST Payment", "Salary", "Misc Income", "Misc Expense",
        "Festival Stock Purchase", "Diwali Sales", "Holi Sales", "Online Order Income",
        "Equipment Repair", "Packaging Material", "Water Bill", "Internet Bill"
    ]
    transactions = []
    start_date = datetime.today() - timedelta(days=90)
    for i in range(180):
        date = start_date + timedelta(days=random.randint(0, 90))
        category = random.choice(categories)
        if category in ["Grocery Sale", "Customer Payment", "Misc Income", "Diwali Sales", "Holi Sales", "Online Order Income"]:
            txn_type = "credit"
            amount = round(random.uniform(500, 25000), 2)
        else:
            txn_type = "debit"
            amount = round(random.uniform(200, 15000), 2)
        transactions.append({
            "date": date.strftime("%Y-%m-%d"),
            "description": category,
            "type": txn_type,
            "amount": amount
        })
    df = pd.DataFrame(transactions)
    df = df.sort_values("date").reset_index(drop=True)
    return df

def get_summary(df):
    total_income = df[df["type"] == "credit"]["amount"].sum()
    total_expense = df[df["type"] == "debit"]["amount"].sum()
    net_balance = total_income - total_expense
    avg_daily_income = total_income / 90
    avg_daily_expense = total_expense / 90
    return {
        "total_income": round(total_income, 2),
        "total_expense": round(total_expense, 2),
        "net_balance": round(net_balance, 2),
        "avg_daily_income": round(avg_daily_income, 2),
        "avg_daily_expense": round(avg_daily_expense, 2)
    }

def get_gst_summary(df):
    taxable_sales = df[df["type"] == "credit"]["amount"].sum()
    gst_collected = round(taxable_sales * 0.18, 2)
    gst_paid = df[df["description"] == "GST Payment"]["amount"].sum()
    gst_due = round(gst_collected - gst_paid, 2)
    return {
        "taxable_sales": round(taxable_sales, 2),
        "gst_collected": gst_collected,
        "gst_paid": round(gst_paid, 2),
        "gst_due": gst_due
    }

def get_peer_benchmark():
    return {
        "avg_income": 485000,
        "avg_expense": 310000,
        "avg_stress_score": 52,
        "top_category": "Grocery Sale",
        "avg_daily_income": 5388
    }

def get_festival_calendar():
    today = datetime.today()
    festivals = [
        {"name": "Eid", "date": datetime(2026, 3, 31), "boost": 45},
        {"name": "Diwali", "date": datetime(2026, 10, 20), "boost": 80},
        {"name": "Holi", "date": datetime(2026, 3, 14), "boost": 35},
        {"name": "Navratri", "date": datetime(2026, 10, 2), "boost": 30},
        {"name": "Christmas", "date": datetime(2026, 12, 25), "boost": 25},
    ]
    upcoming = []
    for f in festivals:
        days_left = (f["date"] - today).days
        if 0 <= days_left <= 60:
            upcoming.append({**f, "days_left": days_left})
    upcoming.sort(key=lambda x: x["days_left"])
    return upcoming