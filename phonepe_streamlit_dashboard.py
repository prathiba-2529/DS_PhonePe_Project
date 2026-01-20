
import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt

st.set_page_config(page_title="PhonePe Transaction Insights", layout="wide")

# CHANGE YOUR MYSQL PASSWORD HERE
engine = create_engine("mysql+pymysql://root:2529@localhost/phonepe")

st.title("PhonePe Transaction Insights Dashboard")
st.markdown("End-to-End Analytics using Python, SQL & Streamlit")

# Sidebar Filters
st.sidebar.header("Filters")

years = pd.read_sql("SELECT DISTINCT year FROM aggregated_transaction ORDER BY year", engine)
selected_year = st.sidebar.selectbox("Select Year", years["year"])

states = pd.read_sql("SELECT DISTINCT state FROM aggregated_transaction ORDER BY state", engine)
selected_state = st.sidebar.selectbox("Select State", states["state"])

# ---------------- TOP STATES ----------------
st.subheader("Top 10 States by Transaction Amount")

df_states = pd.read_sql(f"""
SELECT state, SUM(transaction_amount) AS total_amount
FROM aggregated_transaction
WHERE year = {selected_year}
GROUP BY state
ORDER BY total_amount DESC
LIMIT 10
""", engine)

fig1, ax1 = plt.subplots()
ax1.bar(df_states["state"], df_states["total_amount"])
ax1.set_xticklabels(df_states["state"], rotation=45)
st.pyplot(fig1)

# ---------------- YEAR TREND ----------------
st.subheader("Year-wise Transaction Trend")

df_year = pd.read_sql("""
SELECT year, SUM(transaction_amount) AS total_amount
FROM aggregated_transaction
GROUP BY year
ORDER BY year
""", engine)

fig2, ax2 = plt.subplots()
ax2.plot(df_year["year"], df_year["total_amount"], marker="o")
st.pyplot(fig2)

# ---------------- TRANSACTION TYPE ----------------
st.subheader("Transaction Type Distribution")

df_type = pd.read_sql(f"""
SELECT transaction_type, SUM(transaction_amount) AS total_amount
FROM aggregated_transaction
WHERE year = {selected_year}
GROUP BY transaction_type
""", engine)

fig3, ax3 = plt.subplots()
ax3.pie(df_type["total_amount"], labels=df_type["transaction_type"], autopct="%1.1f%%")
st.pyplot(fig3)

# ---------------- DISTRICT PERFORMANCE ----------------
st.subheader(f"Top 10 Districts in {selected_state} ({selected_year})")

df_district = pd.read_sql(f"""
SELECT district, SUM(transaction_amount) AS total_amount
FROM map_transaction
WHERE state = '{selected_state}' AND year = {selected_year}
GROUP BY district
ORDER BY total_amount DESC
LIMIT 10
""", engine)

st.dataframe(df_district)

# ---------------- BRAND USERS ----------------
st.subheader("Brand-wise PhonePe Users")

df_brand = pd.read_sql("""
SELECT brand, SUM(user_count) AS total_users
FROM aggregated_user
GROUP BY brand
ORDER BY total_users DESC
""", engine)

fig4, ax4 = plt.subplots()
ax4.bar(df_brand["brand"], df_brand["total_users"])
ax4.set_xticklabels(df_brand["brand"], rotation=45)
st.pyplot(fig4)

st.markdown("---")
st.markdown("Developed by Prathiba | PhonePe Pulse Analytics Project")
