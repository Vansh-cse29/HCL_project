
import os
import sys
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
import oracledb
from dotenv import load_dotenv

# Project setup
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")
st.set_page_config(
    page_title="Credit Card Fraud Analytics",
    page_icon="💳",
    layout="wide"
)
# Custom design
st.markdown("""
<style>
    .stApp {
        background-color: #0b1220;
        color: #ffffff;
    }
    [data-testid="stMetric"] {
        background: #172238;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #293951;
    }
    h1, h2, h3 {
        color: #eaf2ff !important;
    }
</style>
""", unsafe_allow_html=True)
@st.cache_data(ttl=300)
def load_data():
    connection = oracledb.connect(
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        service_name=os.getenv("DB_SERVICE")
    )
    try:
        query = """
        SELECT
            TRANSACTION_ID,
            TIME,
            AMOUNT,
            CLASS
        FROM CREDIT_CARD_TRANSACTIONS
        """

        cursor = connection.cursor()
        try:
            cursor.execute(query)
            columns = [col[0] for col in cursor.description]
            rows = cursor.fetchall()
            return pd.DataFrame(rows, columns=columns)
        finally:
            cursor.close()
    finally:
        connection.close()

st.title("💳 Credit Card Fraud Analytics")
st.caption("Python • Oracle SQL • Streamlit • Plotly")

try:
    df = load_data()
except Exception as e:
    st.error(f"Database connection failed: {e}")
    st.stop()

total = len(df)
fraud = int((df["CLASS"] == 1).sum())
normal = total - fraud
fraud_rate = (fraud / total * 100) if total else 0
total_amount = float(df["AMOUNT"].sum())

# KPI cards
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Transactions", f"{total:,}")
c2.metric("Fraud Transactions", f"{fraud:,}")
c3.metric("Fraud Rate", f"{fraud_rate:.4f}%")
c4.metric("Total Amount", f"{total_amount:,.2f}")

st.divider()

# Charts
left, right = st.columns(2)

with left:
    st.subheader("Fraud vs Normal Transactions")
    count_df = pd.DataFrame({
        "Type": ["Normal", "Fraud"],
        "Count": [normal, fraud]
    })
    fig = px.bar(
        count_df,
        x="Type",
        y="Count",
        color="Type",
        color_discrete_map={
         "Normal": "#06b6d4",
         "Fraud": "#ef4444"
        },
        log_y=True,
        text="Count"
    )
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1220",
        plot_bgcolor="#0b1220",
        showlegend=False
    )
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Average Transaction Amount")
    avg_df = df.groupby("CLASS", as_index=False)["AMOUNT"].mean()
    avg_df["Type"] = avg_df["CLASS"].map({
        0: "Normal",
        1: "Fraud"
    })
    fig2 = px.bar(
        avg_df,
        x="Type",
        y="AMOUNT",
        color="Type",
        color_discrete_map={
            "Normal": "#06b6d4",
            "Fraud": "#ef4444"
        },
        labels={"AMOUNT": "Average Amount"}
    )
    fig2.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0b1220",
        plot_bgcolor="#0b1220",
        showlegend=False
    )
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# Fraud explorer
st.subheader("🔎 Transaction Explorer")

selection = st.selectbox(
    "Filter Transactions",
    ["All Transactions", "Fraud Only", "Normal Only"]
)

if selection == "Fraud Only":
    filtered = df[df["CLASS"] == 1]
elif selection == "Normal Only":
    filtered = df[df["CLASS"] == 0]
else:
    filtered = df

st.write(f"Showing {len(filtered):,} transactions")

st.dataframe(
    filtered.sort_values("AMOUNT", ascending=False),
    use_container_width=True,
    hide_index=True
)

st.divider()
st.caption("Credit Card Fraud Analysis | Oracle Database Connected")
