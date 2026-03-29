import streamlit as st
import pandas as pd
from data import generate_merchant_data, get_summary, get_gst_summary, get_peer_benchmark, get_festival_calendar
from backend import calculate_stress_score, get_stress_label, ask_munshi, get_friday_warning, get_loan_eligibility, get_working_capital_forecast, generate_gst_advice
from translations import t

st.set_page_config(page_title="ArthSaathi", page_icon="💰", layout="wide", initial_sidebar_state="expanded")

if "app_lang" not in st.session_state:
    st.session_state.app_lang = "English"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; background-color: #0a0a0f; color: #ffffff; }
.stApp { background: linear-gradient(135deg, #0a0a0f 0%, #0d1117 50%, #0a0a0f 100%); }
section[data-testid="stSidebar"] { background: linear-gradient(180deg, #0d1117 0%, #161b22 100%); border-right: 1px solid #30363d; }
section[data-testid="stSidebar"] * { color: #e6edf3 !important; }
.metric-card { background: linear-gradient(135deg, #161b22 0%, #1c2333 100%); border: 1px solid #30363d; border-radius: 16px; padding: 24px; text-align: center; transition: all 0.3s ease; position: relative; overflow: hidden; }
.metric-card::before { content: ''; position: absolute; top: 0; left: 0; right: 0; height: 2px; background: linear-gradient(90deg, #58a6ff, #bc8cff, #58a6ff); background-size: 200% 100%; animation: shimmer 2s infinite; }
@keyframes shimmer { 0% { background-position: 200% 0; } 100% { background-position: -200% 0; } }
.metric-card:hover { border-color: #58a6ff; transform: translateY(-4px); box-shadow: 0 8px 32px rgba(88,166,255,0.15); }
.metric-value { font-size: 28px; font-weight: 700; margin: 8px 0 4px; }
.metric-label { font-size: 13px; color: #8b949e; font-weight: 500; letter-spacing: 0.5px; }
.metric-icon { font-size: 32px; margin-bottom: 8px; }
.income { color: #3fb950; } .expense { color: #f85149; } .balance { color: #58a6ff; } .daily { color: #bc8cff; }
.stress-container { background: linear-gradient(135deg, #161b22, #1c2333); border: 1px solid #30363d; border-radius: 20px; padding: 32px; text-align: center; margin: 16px 0; }
.stress-score-display { font-size: 72px; font-weight: 800; line-height: 1; margin: 16px 0 8px; }
.section-header { font-size: 20px; font-weight: 600; color: #e6edf3; margin: 32px 0 16px; padding-bottom: 8px; border-bottom: 1px solid #21262d; }
.warning-card { background: linear-gradient(135deg, #1a1a2e, #16213e); border: 1px solid #f85149; border-radius: 12px; padding: 20px; margin: 8px 0; animation: pulse-warning 2s infinite; }
@keyframes pulse-warning { 0%, 100% { box-shadow: 0 0 0 0 rgba(248,81,73,0.2); } 50% { box-shadow: 0 0 0 8px rgba(248,81,73,0); } }
.safe-card { background: linear-gradient(135deg, #0d2818, #0a1f14); border: 1px solid #3fb950; border-radius: 12px; padding: 20px; margin: 8px 0; }
.ai-response-card { background: linear-gradient(135deg, #1c2333, #0d1117); border: 1px solid #58a6ff; border-radius: 16px; padding: 24px; margin: 16px 0; position: relative; animation: fadeInUp 0.5s ease; }
@keyframes fadeInUp { from { opacity: 0; transform: translateY(20px); } to { opacity: 1; transform: translateY(0); } }
.ai-response-card::before { content: '🤖'; position: absolute; top: -16px; left: 24px; font-size: 28px; background: #0d1117; padding: 0 8px; }
.language-pill { display: inline-block; background: linear-gradient(90deg, #58a6ff22, #bc8cff22); border: 1px solid #58a6ff44; border-radius: 20px; padding: 4px 16px; font-size: 12px; color: #58a6ff; margin-bottom: 12px; }
.hero-title { font-size: 42px; font-weight: 800; background: linear-gradient(135deg, #58a6ff, #bc8cff, #f78166); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; line-height: 1.2; margin-bottom: 8px; }
.hero-subtitle { font-size: 18px; color: #8b949e; font-weight: 400; margin-bottom: 32px; }
.tag { display: inline-block; background: #1f6feb22; border: 1px solid #1f6feb44; border-radius: 20px; padding: 4px 12px; font-size: 12px; color: #58a6ff; margin: 2px; }
.progress-bar-container { background: #21262d; border-radius: 10px; height: 12px; overflow: hidden; margin: 8px 0; }
.progress-bar-fill { height: 100%; border-radius: 10px; animation: progressAnim 1.5s ease forwards; }
@keyframes progressAnim { from { width: 0%; } }
.glassmorphism { background: rgba(22,27,34,0.8); border: 1px solid rgba(48,54,61,0.8); border-radius: 16px; padding: 24px; }
.footer { text-align: center; padding: 24px; color: #484f58; font-size: 12px; border-top: 1px solid #21262d; margin-top: 48px; }
.stButton > button { background: linear-gradient(135deg, #1f6feb, #388bfd) !important; color: white !important; border: none !important; border-radius: 10px !important; padding: 12px 32px !important; font-size: 16px !important; font-weight: 600 !important; width: 100% !important; transition: all 0.3s ease !important; }
.stButton > button:hover { transform: translateY(-2px) !important; box-shadow: 0 8px 24px rgba(31,111,235,0.4) !important; }
.stSelectbox > div > div { background: #161b22 !important; border: 1px solid #30363d !important; border-radius: 10px !important; color: #e6edf3 !important; }
.festival-card { background: linear-gradient(135deg, #1a0a2e, #2d1b69); border: 1px solid #bc8cff; border-radius: 12px; padding: 20px; margin: 8px 0; transition: all 0.3s ease; }
.festival-card:hover { transform: translateY(-2px); box-shadow: 0 8px 24px rgba(188,140,255,0.2); }
.loan-card { background: linear-gradient(135deg, #0d2818, #1a3a2a); border: 1px solid #3fb950; border-radius: 16px; padding: 24px; margin: 8px 0; }
.loan-denied { background: linear-gradient(135deg, #2e0d0d, #3a1a1a); border: 1px solid #f85149; border-radius: 16px; padding: 24px; margin: 8px 0; }
.benchmark-card { background: linear-gradient(135deg, #161b22, #1c2333); border: 1px solid #30363d; border-radius: 12px; padding: 20px; margin: 8px 0; }
.gst-card { background: linear-gradient(135deg, #0d1a2e, #1a2a3e); border: 1px solid #58a6ff; border-radius: 16px; padding: 24px; margin: 8px 0; }
</style>
""", unsafe_allow_html=True)

df = generate_merchant_data()
summary = get_summary(df)
score = calculate_stress_score(summary)
label, description = get_stress_label(score)
warning, message = get_friday_warning(summary)
gst = get_gst_summary(df)
peer = get_peer_benchmark()
festivals = get_festival_calendar()
loan = get_loan_eligibility(summary, score)
forecast = get_working_capital_forecast(summary)
score_color = "#f85149" if score >= 75 else "#f0883e" if score >= 50 else "#d29922" if score >= 25 else "#3fb950"

with st.sidebar:
    st.markdown(f"""
    <div style='text-align:center;padding:20px 0;border-bottom:1px solid #30363d;margin-bottom:20px;'>
        <div style='font-size:48px;'>💰</div>
        <div style='font-size:22px;font-weight:700;color:#e6edf3;'>{t(st.session_state.app_lang, "app_title")}</div>
        <div style='font-size:12px;color:#8b949e;margin-top:4px;'>Har Dukaan Ka Apna Munshi</div>
    </div>
    """, unsafe_allow_html=True)

    st.session_state.app_lang = st.selectbox("🌐 App Language", ["English", "Hindi", "Hinglish"], index=["English", "Hindi", "Hinglish"].index(st.session_state.app_lang))
    lang = st.session_state.app_lang

    st.markdown(f"### {t(lang, 'nav_title')}")
    page = st.radio("", ["🏠 Dashboard", "📊 Analytics", "🎪 Festival Predictor", "🏦 Loan Eligibility", "📋 GST Assistant", "🔍 Peer Benchmark", "📈 Capital Forecast", "🎙️ Ask Munshi", "📒 Transactions"], label_visibility="collapsed")

    st.markdown("---")
    st.markdown(f"""
    <div style='background:#161b22;border-radius:10px;padding:16px;border:1px solid #30363d;'>
        <div style='font-size:13px;color:#8b949e;'>{t(lang, "business_name")}</div>
        <div style='font-weight:600;color:#e6edf3;margin-bottom:8px;'>Sharma General Store</div>
        <div style='font-size:13px;color:#8b949e;'>{t(lang, "location")}</div>
        <div style='font-weight:600;color:#e6edf3;margin-bottom:8px;'>Delhi, India</div>
        <div style='font-size:13px;color:#8b949e;'>{t(lang, "stress_score")}</div>
        <div style='font-weight:800;font-size:24px;color:{score_color};'>{score}/100</div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("<div style='font-size:11px;color:#484f58;text-align:center;'>Built for Fin-O-Hack by Paytm<br><span style='color:#58a6ff;'>ArthSaathi v2.0</span></div>", unsafe_allow_html=True)

lang = st.session_state.app_lang

if "🏠 Dashboard" in page:
    st.markdown(f"""
    <div class='hero-title'>{t(lang, "app_title")}</div>
    <div class='hero-subtitle'>{t(lang, "app_subtitle")}</div>
    <span class='tag'>🤖 AI Powered</span>
    <span class='tag'>🇮🇳 Made for India</span>
    <span class='tag'>🏪 SMB First</span>
    <span class='tag'>🗣️ Hindi Ready</span>
    <span class='tag'>📊 GST Ready</span>
    <span class='tag'>🎪 Festival Smart</span>
    """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"<div class='metric-card'><div class='metric-icon'>📈</div><div class='metric-label'>{t(lang,'total_income')}</div><div class='metric-value income'>₹{summary['total_income']:,.0f}</div><div style='font-size:12px;color:#3fb950;margin-top:4px;'>{t(lang,'last_90')}</div></div>", unsafe_allow_html=True)
    with col2:
        st.markdown(f"<div class='metric-card'><div class='metric-icon'>📉</div><div class='metric-label'>{t(lang,'total_expense')}</div><div class='metric-value expense'>₹{summary['total_expense']:,.0f}</div><div style='font-size:12px;color:#f85149;margin-top:4px;'>{t(lang,'last_90')}</div></div>", unsafe_allow_html=True)
    with col3:
        bal_color = "#3fb950" if summary['net_balance'] > 0 else "#f85149"
        st.markdown(f"<div class='metric-card'><div class='metric-icon'>💵</div><div class='metric-label'>{t(lang,'net_balance')}</div><div class='metric-value' style='color:{bal_color};'>₹{summary['net_balance']:,.0f}</div><div style='font-size:12px;color:{bal_color};margin-top:4px;'>{t(lang,'profit') if summary['net_balance'] > 0 else t(lang,'loss')}</div></div>", unsafe_allow_html=True)
    with col4:
        st.markdown(f"<div class='metric-card'><div class='metric-icon'>📅</div><div class='metric-label'>{t(lang,'avg_daily')}</div><div class='metric-value daily'>₹{summary['avg_daily_income']:,.0f}</div><div style='font-size:12px;color:#bc8cff;margin-top:4px;'>{t(lang,'per_day')}</div></div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col_stress, col_warning = st.columns([1, 1])
    with col_stress:
        score_emoji = "🔴" if score >= 75 else "🟠" if score >= 50 else "🟡" if score >= 25 else "🟢"
        st.markdown(f"""
        <div class='stress-container'>
            <div class='metric-label' style='font-size:14px;letter-spacing:2px;'>{t(lang,'fin_stress')}</div>
            <div class='stress-score-display' style='color:{score_color};'>{score}</div>
            <div style='font-size:13px;color:#8b949e;margin-bottom:16px;'>{t(lang,'out_of')}</div>
            <div class='progress-bar-container'>
                <div class='progress-bar-fill' style='width:{score}%;background:linear-gradient(90deg,#3fb950,#d29922,#f85149);'></div>
            </div>
            <div style='display:flex;justify-content:space-between;font-size:11px;color:#484f58;margin-top:4px;'>
                <span>{t(lang,'healthy')}</span><span>{t(lang,'moderate')}</span><span>{t(lang,'critical')}</span>
            </div>
            <div style='margin-top:16px;font-size:18px;font-weight:600;color:{score_color};'>{score_emoji} {label}</div>
            <div style='font-size:13px;color:#8b949e;margin-top:4px;'>{description}</div>
        </div>
        """, unsafe_allow_html=True)
    with col_warning:
        if warning:
            st.markdown(f"""
            <div class='warning-card'>
                <div style='font-size:24px;margin-bottom:8px;'>⚠️</div>
                <div style='font-size:16px;font-weight:600;color:#f85149;margin-bottom:8px;'>{t(lang,'cash_alert')}</div>
                <div style='font-size:14px;color:#e6edf3;line-height:1.6;'>{message}</div>
                <div style='margin-top:16px;padding:12px;background:#f8514911;border-radius:8px;font-size:13px;color:#f85149;'>{t(lang,'loan_tip')}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class='safe-card'>
                <div style='font-size:24px;margin-bottom:8px;'>✅</div>
                <div style='font-size:16px;font-weight:600;color:#3fb950;margin-bottom:8px;'>{t(lang,'stable')}</div>
                <div style='font-size:14px;color:#e6edf3;line-height:1.6;'>{message}</div>
                <div style='margin-top:16px;padding:12px;background:#3fb95011;border-radius:8px;font-size:13px;color:#3fb950;'>{t(lang,'save_tip')}</div>
            </div>
            """, unsafe_allow_html=True)

    if festivals:
        st.markdown(f"<div class='section-header'>🎪 {t(lang,'festival_title')}</div>", unsafe_allow_html=True)
        fcols = st.columns(len(festivals))
        for i, f in enumerate(festivals):
            with fcols[i]:
                st.markdown(f"""
                <div class='festival-card'>
                    <div style='font-size:24px;'>🎉</div>
                    <div style='font-weight:700;color:#bc8cff;font-size:16px;margin:4px 0;'>{f['name']}</div>
                    <div style='font-size:13px;color:#8b949e;'>{f['days_left']} {t(lang,'days_left')}</div>
                    <div style='font-size:13px;color:#3fb950;margin-top:8px;'>+{f['boost']}% {t(lang,'boost')}</div>
                    <div style='margin-top:8px;font-size:12px;color:#d29922;'>{t(lang,'stock_now')}</div>
                </div>
                """, unsafe_allow_html=True)

elif "📊 Analytics" in page:
    st.markdown(f"<div class='hero-title' style='font-size:32px;'>📊 {t(lang,'analytics_title')}</div>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    df['date'] = pd.to_datetime(df['date'])
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"<div class='section-header'>💹 {t(lang,'income_vs_exp')}</div>", unsafe_allow_html=True)
        st.bar_chart(df.groupby('type')['amount'].sum().reset_index().set_index('type'))
    with col2:
        st.markdown(f"<div class='section-header'>📂 {t(lang,'spending_cat')}</div>", unsafe_allow_html=True)
        st.bar_chart(df[df['type']=='debit'].groupby('description')['amount'].sum().reset_index().set_index('description'))
    st.markdown(f"<div class='section-header'>📈 {t(lang,'daily_vol')}</div>", unsafe_allow_html=True)
    st.line_chart(df.groupby('date')['amount'].sum().reset_index().set_index('date'))

elif "🎪 Festival Predictor" in page:
    st.markdown(f"<div class='hero-title' style='font-size:32px;'>🎪 {t(lang,'festival_page')}</div>", unsafe_allow_html=True)
    st.markdown(f"<div style='color:#8b949e;margin-bottom:24px;'>{t(lang,'festival_sub')}</div>", unsafe_allow_html=True)
    if festivals:
        for f in festivals:
            expected_extra = round(summary['avg_daily_income'] * (f['boost']/100) * 7)
            stock_needed = round(expected_extra * 0.6)
            st.markdown(f"""
            <div class='festival-card' style='margin-bottom:16px;'>
                <div style='display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:16px;'>
                    <div>
                        <div style='font-size:28px;font-weight:800;color:#bc8cff;'>{f['name']} 🎉</div>
                        <div style='font-size:14px;color:#8b949e;margin-top:4px;'>{f['days_left']} {t(lang,'days_left')}</div>
                    </div>
                    <div style='text-align:right;'>
                        <div style='font-size:13px;color:#8b949e;'>{t(lang,'boost')}</div>
                        <div style='font-size:24px;font-weight:700;color:#3fb950;'>+{f['boost']}%</div>
                    </div>
                </div>
                <div style='margin-top:16px;display:flex;gap:16px;flex-wrap:wrap;'>
                    <div style='flex:1;min-width:150px;background:#1a0a2e;border-radius:8px;padding:12px;'>
                        <div style='font-size:12px;color:#8b949e;'>{t(lang,'extra_revenue')}</div>
                        <div style='font-size:18px;font-weight:600;color:#3fb950;'>₹{expected_extra:,}</div>
                    </div>
                    <div style='flex:1;min-width:150px;background:#1a0a2e;border-radius:8px;padding:12px;'>
                        <div style='font-size:12px;color:#8b949e;'>{t(lang,'stock_budget')}</div>
                        <div style='font-size:18px;font-weight:600;color:#d29922;'>₹{stock_needed:,}</div>
                    </div>
                    <div style='flex:1;min-width:150px;background:#1a0a2e;border-radius:8px;padding:12px;'>
                        <div style='font-size:12px;color:#8b949e;'>{t(lang,'days_prepare')}</div>
                        <div style='font-size:18px;font-weight:600;color:#58a6ff;'>{f['days_left']}</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='safe-card'><div style='font-size:16px;color:#3fb950;'>{t(lang,'no_festival')}</div></div>", unsafe_allow_html=True)

elif "🏦 Loan Eligibility" in page:
    st.markdown(f"<div class='hero-title' style='font-size:32px;'>🏦 {t(lang,'loan_title')}</div>", unsafe_allow_html=True)
    st.markdown(f"<div style='color:#8b949e;margin-bottom:24px;'>{t(lang,'loan_sub')}</div>", unsafe_allow_html=True)
    if loan['eligible']:
        st.markdown(f"""
        <div class='loan-card'>
            <div style='font-size:32px;margin-bottom:8px;'>✅</div>
            <div style='font-size:22px;font-weight:700;color:#3fb950;margin-bottom:8px;'>{t(lang,'eligible')}</div>
            <div style='font-size:14px;color:#8b949e;margin-bottom:20px;'>{loan['reason']}</div>
            <div style='display:flex;gap:16px;flex-wrap:wrap;'>
                <div style='flex:1;min-width:150px;background:#0a1f14;border-radius:8px;padding:16px;text-align:center;'>
                    <div style='font-size:12px;color:#8b949e;'>{t(lang,'rec_loan')}</div>
                    <div style='font-size:28px;font-weight:800;color:#3fb950;'>₹{loan['amount']:,}</div>
                </div>
                <div style='flex:1;min-width:150px;background:#0a1f14;border-radius:8px;padding:16px;text-align:center;'>
                    <div style='font-size:12px;color:#8b949e;'>{t(lang,'based_on')}</div>
                    <div style='font-size:16px;font-weight:600;color:#58a6ff;'>{t(lang,'days_data')}</div>
                </div>
                <div style='flex:1;min-width:150px;background:#0a1f14;border-radius:8px;padding:16px;text-align:center;'>
                    <div style='font-size:12px;color:#8b949e;'>{t(lang,'stress_score')}</div>
                    <div style='font-size:28px;font-weight:800;color:{score_color};'>{score}/100</div>
                </div>
            </div>
            <div style='margin-top:16px;padding:12px;background:#3fb95011;border-radius:8px;font-size:13px;color:#3fb950;'>{t(lang,'loan_tip2')}</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
        <div class='loan-denied'>
            <div style='font-size:32px;margin-bottom:8px;'>❌</div>
            <div style='font-size:22px;font-weight:700;color:#f85149;margin-bottom:8px;'>{t(lang,'not_eligible')}</div>
            <div style='font-size:14px;color:#8b949e;margin-bottom:16px;'>{loan['reason']}</div>
            <div style='padding:12px;background:#f8514911;border-radius:8px;font-size:13px;color:#f85149;'>{t(lang,'improve_tip')}</div>
        </div>
        """, unsafe_allow_html=True)

elif "📋 GST Assistant" in page:
    st.markdown(f"<div class='hero-title' style='font-size:32px;'>📋 {t(lang,'gst_title')}</div>", unsafe_allow_html=True)
    st.markdown(f"<div style='color:#8b949e;margin-bottom:24px;'>{t(lang,'gst_sub')}</div>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class='gst-card'>
            <div style='font-size:13px;color:#8b949e;margin-bottom:16px;letter-spacing:1px;'>{t(lang,'gst_summary')}</div>
            <div style='display:flex;flex-direction:column;gap:12px;'>
                <div style='display:flex;justify-content:space-between;padding:10px;background:#0d1a2e;border-radius:8px;'>
                    <span style='color:#8b949e;font-size:13px;'>{t(lang,'taxable_sales')}</span>
                    <span style='color:#e6edf3;font-weight:600;'>₹{gst['taxable_sales']:,.0f}</span>
                </div>
                <div style='display:flex;justify-content:space-between;padding:10px;background:#0d1a2e;border-radius:8px;'>
                    <span style='color:#8b949e;font-size:13px;'>{t(lang,'gst_collected')}</span>
                    <span style='color:#3fb950;font-weight:600;'>₹{gst['gst_collected']:,.0f}</span>
                </div>
                <div style='display:flex;justify-content:space-between;padding:10px;background:#0d1a2e;border-radius:8px;'>
                    <span style='color:#8b949e;font-size:13px;'>{t(lang,'gst_paid')}</span>
                    <span style='color:#58a6ff;font-weight:600;'>₹{gst['gst_paid']:,.0f}</span>
                </div>
                <div style='display:flex;justify-content:space-between;padding:12px;background:#1a0a0a;border-radius:8px;border:1px solid #f85149;'>
                    <span style='color:#f85149;font-size:14px;font-weight:600;'>{t(lang,'gst_due')}</span>
                    <span style='color:#f85149;font-weight:800;font-size:18px;'>₹{gst['gst_due']:,.0f}</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        ai_lang = st.selectbox(t(lang,"choose_lang"), ["Hindi", "English", "Hinglish"])
        if st.button(t(lang,"gst_btn")):
            with st.spinner(t(lang,"gst_spin")):
                advice = generate_gst_advice(gst, ai_lang)
                st.markdown(f"""
                <div class='ai-response-card'>
                    <div class='language-pill'>🌐 {ai_lang}</div>
                    <div style='font-size:15px;line-height:1.8;color:#e6edf3;'>{advice}</div>
                </div>
                """, unsafe_allow_html=True)

elif "🔍 Peer Benchmark" in page:
    st.markdown(f"<div class='hero-title' style='font-size:32px;'>🔍 {t(lang,'peer_title')}</div>", unsafe_allow_html=True)
    st.markdown(f"<div style='color:#8b949e;margin-bottom:24px;'>{t(lang,'peer_sub')}</div>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"<div class='section-header'>📊 {t(lang,'your_store')}</div>", unsafe_allow_html=True)
        st.markdown(f"""
        <div class='benchmark-card'>
            <div style='display:flex;flex-direction:column;gap:10px;'>
                <div style='display:flex;justify-content:space-between;padding:10px;background:#0d1117;border-radius:8px;'>
                    <span style='color:#8b949e;font-size:13px;'>{t(lang,'avg_income')}</span>
                    <span style='color:#3fb950;font-weight:600;'>₹{summary['total_income']:,.0f}</span>
                </div>
                <div style='display:flex;justify-content:space-between;padding:10px;background:#0d1117;border-radius:8px;'>
                    <span style='color:#8b949e;font-size:13px;'>{t(lang,'avg_expense')}</span>
                    <span style='color:#f85149;font-weight:600;'>₹{summary['total_expense']:,.0f}</span>
                </div>
                <div style='display:flex;justify-content:space-between;padding:10px;background:#0d1117;border-radius:8px;'>
                    <span style='color:#8b949e;font-size:13px;'>{t(lang,'stress_score')}</span>
                    <span style='color:{score_color};font-weight:600;'>{score}/100</span>
                </div>
                <div style='display:flex;justify-content:space-between;padding:10px;background:#0d1117;border-radius:8px;'>
                    <span style='color:#8b949e;font-size:13px;'>{t(lang,'avg_daily_peer')}</span>
                    <span style='color:#bc8cff;font-weight:600;'>₹{summary['avg_daily_income']:,.0f}</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"<div class='section-header'>🏪 {t(lang,'peer_stores')}</div>", unsafe_allow_html=True)
        st.markdown(f"""
        <div class='benchmark-card'>
            <div style='display:flex;flex-direction:column;gap:10px;'>
                <div style='display:flex;justify-content:space-between;padding:10px;background:#0d1117;border-radius:8px;'>
                    <span style='color:#8b949e;font-size:13px;'>{t(lang,'avg_income')}</span>
                    <span style='color:#3fb950;font-weight:600;'>₹{peer['avg_income']:,}</span>
                </div>
                <div style='display:flex;justify-content:space-between;padding:10px;background:#0d1117;border-radius:8px;'>
                    <span style='color:#8b949e;font-size:13px;'>{t(lang,'avg_expense')}</span>
                    <span style='color:#f85149;font-weight:600;'>₹{peer['avg_expense']:,}</span>
                </div>
                <div style='display:flex;justify-content:space-between;padding:10px;background:#0d1117;border-radius:8px;'>
                    <span style='color:#8b949e;font-size:13px;'>{t(lang,'avg_stress')}</span>
                    <span style='color:#d29922;font-weight:600;'>{peer['avg_stress_score']}/100</span>
                </div>
                <div style='display:flex;justify-content:space-between;padding:10px;background:#0d1117;border-radius:8px;'>
                    <span style='color:#8b949e;font-size:13px;'>{t(lang,'avg_daily_peer')}</span>
                    <span style='color:#bc8cff;font-weight:600;'>₹{peer['avg_daily_income']:,}</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    income_diff = summary['total_income'] - peer['avg_income']
    diff_color = "#3fb950" if income_diff >= 0 else "#f85149"
    diff_word = t(lang,'above') if income_diff >= 0 else t(lang,'below')
    st.markdown(f"""
    <div style='background:linear-gradient(135deg,#161b22,#1c2333);border:1px solid #30363d;border-radius:12px;padding:20px;margin-top:16px;text-align:center;'>
        <div style='font-size:14px;color:#8b949e;'>Your income is</div>
        <div style='font-size:32px;font-weight:800;color:{diff_color};'>₹{abs(income_diff):,.0f} {diff_word}</div>
        <div style='font-size:14px;color:#8b949e;'>{t(lang,'peer_note')}</div>
    </div>
    """, unsafe_allow_html=True)

elif "📈 Capital Forecast" in page:
    st.markdown(f"<div class='hero-title' style='font-size:32px;'>📈 {t(lang,'forecast_title')}</div>", unsafe_allow_html=True)
    st.markdown(f"<div style='color:#8b949e;margin-bottom:24px;'>{t(lang,'forecast_sub')}</div>", unsafe_allow_html=True)
    forecast_df = pd.DataFrame(forecast)
    st.line_chart(forecast_df.set_index('week')[['projected_income','projected_expense','balance']])
    st.markdown("<br>", unsafe_allow_html=True)
    cols = st.columns(4)
    for i, week in enumerate(forecast):
        with cols[i]:
            bal_color = "#3fb950" if week['balance'] > 0 else "#f85149"
            st.markdown(f"""
            <div class='benchmark-card' style='text-align:center;'>
                <div style='font-size:14px;font-weight:600;color:#e6edf3;margin-bottom:12px;'>{week['week']}</div>
                <div style='font-size:12px;color:#8b949e;'>{t(lang,'week_income')}</div>
                <div style='font-size:16px;font-weight:600;color:#3fb950;'>₹{week['projected_income']:,}</div>
                <div style='font-size:12px;color:#8b949e;margin-top:8px;'>{t(lang,'week_expense')}</div>
                <div style='font-size:16px;font-weight:600;color:#f85149;'>₹{week['projected_expense']:,}</div>
                <div style='font-size:12px;color:#8b949e;margin-top:8px;'>{t(lang,'week_balance')}</div>
                <div style='font-size:18px;font-weight:800;color:{bal_color};'>₹{week['balance']:,}</div>
            </div>
            """, unsafe_allow_html=True)

elif "🎙️ Ask Munshi" in page:
    st.markdown(f"<div class='hero-title' style='font-size:32px;'>🎙️ {t(lang,'munshi_title')}</div>", unsafe_allow_html=True)
    st.markdown(f"<div style='color:#8b949e;margin-bottom:24px;'>{t(lang,'munshi_sub')}</div>", unsafe_allow_html=True)

    st.markdown(f"""
    <div class='glassmorphism' style='margin-bottom:24px;'>
        <div style='display:flex;gap:24px;flex-wrap:wrap;'>
            <div style='text-align:center;flex:1;min-width:100px;'>
                <div style='font-size:32px;'>💰</div>
                <div style='font-size:13px;color:#8b949e;margin-top:4px;'>{t(lang,'week_income')}</div>
                <div style='font-size:18px;font-weight:600;color:#3fb950;'>₹{summary['total_income']:,.0f}</div>
            </div>
            <div style='text-align:center;flex:1;min-width:100px;'>
                <div style='font-size:32px;'>📉</div>
                <div style='font-size:13px;color:#8b949e;margin-top:4px;'>{t(lang,'week_expense')}</div>
                <div style='font-size:18px;font-weight:600;color:#f85149;'>₹{summary['total_expense']:,.0f}</div>
            </div>
            <div style='text-align:center;flex:1;min-width:100px;'>
                <div style='font-size:32px;'>🧠</div>
                <div style='font-size:13px;color:#8b949e;margin-top:4px;'>{t(lang,'stress_score')}</div>
                <div style='font-size:18px;font-weight:600;color:#58a6ff;'>{score}/100</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    ai_lang = st.selectbox(t(lang, "choose_lang"), ["Hindi", "English", "Hinglish"])

    st.markdown(f"""
    <div style='background:#161b22;border-radius:12px;padding:16px;margin:16px 0;border:1px solid #30363d;'>
        <div style='font-size:13px;color:#8b949e;margin-bottom:8px;'>{t(lang,'ask_examples')}</div>
        <div style='font-size:13px;color:#58a6ff;'>{t(lang,'q1')}</div>
        <div style='font-size:13px;color:#58a6ff;'>{t(lang,'q2')}</div>
        <div style='font-size:13px;color:#58a6ff;'>{t(lang,'q3')}</div>
    </div>
    """, unsafe_allow_html=True)

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    for chat in st.session_state.chat_history:
        if chat["role"] == "user":
            st.markdown(f"""
            <div style='display:flex;justify-content:flex-end;margin:8px 0;'>
                <div style='background:#1f6feb;color:white;padding:12px 16px;border-radius:16px 16px 4px 16px;max-width:70%;font-size:14px;line-height:1.6;'>{chat["content"]}</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div style='display:flex;justify-content:flex-start;margin:8px 0;'>
                <div style='background:#161b22;border:1px solid #30363d;color:#e6edf3;padding:12px 16px;border-radius:16px 16px 16px 4px;max-width:70%;font-size:14px;line-height:1.6;'>🤖 {chat["content"]}</div>
            </div>
            """, unsafe_allow_html=True)

    user_input = st.text_input("💬 Apna sawaal likhो...", placeholder="e.g. Kya mujhe loan lena chahiye? / Should I restock before Eid?")

    col_btn1, col_btn2 = st.columns([3, 1])
    with col_btn1:
        send = st.button(t(lang, "ask_btn"))
    with col_btn2:
        if st.button("🗑️ Clear"):
            st.session_state.chat_history = []
            st.rerun()

    if send and user_input.strip():
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        with st.spinner(t(lang, "munshi_spin")):
            response = ask_munshi(summary, ai_lang, user_input)
            st.session_state.chat_history.append({"role": "munshi", "content": response})
        st.rerun()


elif "📒 Transactions" in page:
    st.markdown(f"<div class='hero-title' style='font-size:32px;'>📒 {t(lang,'txn_title')}</div>", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        filter_type = st.selectbox(t(lang,"filter_type"), ["All", "credit", "debit"])
    with col2:
        filter_cat = st.selectbox(t(lang,"filter_cat"), ["All"] + list(df['description'].unique()))
    with col3:
        sort_by = st.selectbox(t(lang,"sort_by"), ["date", "amount"])
    filtered = df.copy()
    if filter_type != "All":
        filtered = filtered[filtered['type'] == filter_type]
    if filter_cat != "All":
        filtered = filtered[filtered['description'] == filter_cat]
    filtered = filtered.sort_values(sort_by, ascending=False)
    m1, m2, m3 = st.columns(3)
    m1.metric(t(lang,"transactions"), len(filtered))
    m2.metric(t(lang,"total_credits"), f"₹{filtered[filtered['type']=='credit']['amount'].sum():,.0f}")
    m3.metric(t(lang,"total_debits"), f"₹{filtered[filtered['type']=='debit']['amount'].sum():,.0f}")
    st.markdown("<br>", unsafe_allow_html=True)
    st.dataframe(filtered, use_container_width=True, height=500)

st.markdown(f"""
<div class='footer'>
    {t(lang,'footer')}
</div>
""", unsafe_allow_html=True)