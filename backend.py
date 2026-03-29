import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def calculate_stress_score(summary):
    income = summary["total_income"]
    expense = summary["total_expense"]
    if income == 0:
        return 100
    ratio = expense / income
    if ratio >= 0.95:
        return 90
    elif ratio >= 0.80:
        return 70
    elif ratio >= 0.60:
        return 45
    elif ratio >= 0.40:
        return 25
    else:
        return 10

def get_stress_label(score):
    if score >= 75:
        return "🔴 Critical", "Your business is under severe financial stress."
    elif score >= 50:
        return "🟠 High", "Expenses are eating into your income significantly."
    elif score >= 25:
        return "🟡 Moderate", "Business is stable but watch your expenses."
    else:
        return "🟢 Healthy", "Your business finances look good!"
    



def ask_munshi(summary, language="Hindi", user_question=""):
    prompt = f"""
You are ArthSaathi — a friendly, wise financial advisor for small Indian shop owners.
Speak in simple {language}. Be warm, conversational and helpful.
Keep your response under 120 words.

Merchant financial data for last 90 days:
- Total Income: Rs {summary['total_income']}
- Total Expenses: Rs {summary['total_expense']}
- Net Balance: Rs {summary['net_balance']}
- Average Daily Income: Rs {summary['avg_daily_income']}
- Average Daily Expense: Rs {summary['avg_daily_expense']}

User's Question: {user_question if user_question else "Mere business ka overall haal batao"}

Answer the user's SPECIFIC question directly using their financial data above.
Be specific with numbers. Give one clear actionable advice at the end.
Respond in {language} only.
"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=250
    )
    return response.choices[0].message.content

def get_loan_eligibility(summary, score):
    income = summary["total_income"]
    net = summary["net_balance"]
    if score <= 25 and net > 0:
        eligible = True
        amount = round(income * 0.4)
        reason = "Strong income and low stress score make you eligible."
    elif score <= 45 and net > 0:
        eligible = True
        amount = round(income * 0.2)
        reason = "Moderate profile. Small loan recommended."
    else:
        eligible = False
        amount = 0
        reason = "Reduce expenses first to improve eligibility."
    return {"eligible": eligible, "amount": amount, "reason": reason}

def get_working_capital_forecast(summary):
    avg_daily_income = summary["avg_daily_income"]
    avg_daily_expense = summary["avg_daily_expense"]
    forecast = []
    balance = summary["net_balance"]
    for week in range(1, 5):
        projected_income = avg_daily_income * 7
        projected_expense = avg_daily_expense * 7
        balance += projected_income - projected_expense
        forecast.append({
            "week": f"Week {week}",
            "projected_income": round(projected_income),
            "projected_expense": round(projected_expense),
            "balance": round(balance)
        })
    return forecast

def get_friday_warning(summary):
    avg_daily = summary["avg_daily_income"]
    weekly_expense = summary["total_expense"] / 13
    if weekly_expense > (avg_daily * 5):
        return True, f"This week your expenses (Rs {round(weekly_expense)}) may exceed your income (Rs {round(avg_daily * 5)}). Plan carefully!"
    else:
        return False, f"This week looks financially stable. Expected income: Rs {round(avg_daily * 5)}"

def generate_gst_advice(gst_summary, language="Hindi"):
    prompt = f"""
You are ArthSaathi, a GST advisor for small Indian shop owners.
Speak in simple {language}. Keep under 80 words.

GST Summary:
- Total Sales: Rs {gst_summary['taxable_sales']}
- GST Collected: Rs {gst_summary['gst_collected']}
- GST Already Paid: Rs {gst_summary['gst_paid']}
- GST Still Due: Rs {gst_summary['gst_due']}

Tell them:
1. How much GST they owe
2. When to pay
3. One simple tip

Respond in {language} only.
"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=150
    )
    return response.choices[0].message.content