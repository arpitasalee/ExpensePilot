import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
from agent import ExpenseAgent
from utils import load_data

# ---------------- CONFIG ----------------
st.set_page_config(page_title="ExpensePilot", layout="wide")

# ---------------- STYLING ----------------
st.markdown("""
<style>
body {
    background-color: #0e1117;
}
.card {
    background-color: #1c1f26;
    padding: 20px;
    border-radius: 12px;
    margin-bottom: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("💳 ExpensePilot – AI Financial Assistant")

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Controls")
budget = st.sidebar.slider("Set Monthly Budget", 5000, 100000, 70000, step=5000)
uploaded_file = st.sidebar.file_uploader("Upload CSV", type=["csv"])

# ---------------- TABS ----------------
tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["🏠 Dashboard", "📊 Analytics", "🤖 AI Insights", "📅 Planner", "📥 Reports"]
)

if uploaded_file:
    df = load_data(uploaded_file)
    agent = ExpenseAgent(df)

    steps, summary, category, amount, insights, suggestions, total = agent.run_agent(budget)

    # ---------------- DASHBOARD ----------------
    with tab1:
        st.header("🏠 Overview")

        col1, col2, col3 = st.columns(3)
        col1.metric("💰 Total Spending", f"₹{total}")
        col2.metric("📂 Top Category", category)
        col3.metric("🧾 Transactions", len(df))

        st.bar_chart(summary)

        if total < budget:
            st.success("🎉 Great! You are within budget!")
            st.balloons()
        else:
            st.error("⚠️ Budget exceeded!")

    # ---------------- ANALYTICS ----------------
    with tab2:
        st.header("📊 Analytics")

        df['date'] = pd.to_datetime(df['date'])
        df['date'] = pd.to_datetime(df['date'])
        df['month'] = df['date'].dt.to_period('M').astype(str)
        monthly = df.groupby('month')['amount'].sum().sort_index()

        #monthly = df.groupby('month')['amount'].sum()

        st.subheader("📈 Monthly Trend")
        st.line_chart(monthly, height=400)
        st.caption("📈 Monthly spending trend analysis")

        st.subheader("🥧 Category Distribution")
        fig, ax = plt.subplots()
        ax.pie(summary, labels=summary.index, autopct='%1.1f%%')
        st.pyplot(fig)

        category_filter = st.selectbox("Filter Category", df['category'].unique())
        st.write(df[df['category'] == category_filter])

        monthly_growth = monthly.pct_change() * 100
        st.subheader("📊 Monthly Growth (%)")
        st.line_chart(monthly_growth)

    # ---------------- AI INSIGHTS ----------------
    with tab3:
        st.header("🤖 AI Insights")

        st.subheader("🧠 Smart Insights")
        for ins in insights:
            st.markdown(f"<div class='card'>{ins}</div>", unsafe_allow_html=True)

        st.subheader("💡 Recommendations")
        for sug in suggestions:
            st.markdown(f"<div class='card'>{sug}</div>", unsafe_allow_html=True)

        st.subheader("📊 Budget Usage")
        usage = total / budget
        st.progress(min(usage, 1.0))
        st.write(f"{round(usage*100,2)}% used")

        st.subheader("🔮 What-if Analysis")
        reduce = st.slider("Reduce spending %", 0, 50, 10)
        new_total = total * (1 - reduce/100)

        st.write(f"New Spending: ₹{int(new_total)}")

        if new_total < budget:
            st.success("🎯 This keeps you within budget!")
        else:
            st.warning("⚠️ Still over budget")

        st.subheader("⚙️ Agent Thinking")
        for step in steps:
            st.write("👉", step)

    # ---------------- PLANNER ----------------
    with tab4:
        st.header("📅 Planner")

        goal = st.number_input("Savings Goal", 1000, 50000, 10000)
        remaining = budget - total

        st.write(f"Remaining Budget: ₹{remaining}")

        if remaining > goal:
            st.success("🎉 Goal achievable!")
        else:
            st.warning("⚠️ Reduce spending to meet goal")

    # ---------------- REPORT ----------------
    with tab5:
        st.header("📥 Reports")

        st.download_button(
            "Download CSV",
            df.to_csv(index=False),
            file_name="report.csv"
        )

        st.write(summary)

else:
    st.info("👈 Upload your CSV file to start")