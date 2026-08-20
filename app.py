import streamlit as st

from src.loan_calculator import calculate_reducing_emi, calculate_flat_interest_loan
from src.rd_calculator import calculate_rd_maturity


st.set_page_config(
    page_title="Financial Calculator Engine",
    page_icon="💰",
    layout="wide",
)

st.title("💰 Financial Calculator Engine")
st.caption("A Python-based financial calculation engine for loans and recurring deposits.")

tab1, tab2 = st.tabs(["🏦 Loan Calculator", "📈 RD Calculator"])

with tab1:
    st.subheader("Loan Calculator")

    col1, col2, col3 = st.columns(3)
    with col1:
        principal = st.number_input("Loan Amount (₹)", min_value=1.0, value=100000.0, step=5000.0)
    with col2:
        rate = st.number_input("Annual Interest Rate (%)", min_value=0.0, value=12.0, step=0.25)
    with col3:
        tenure = st.number_input("Tenure (Months)", min_value=1, value=12, step=1)

    model = st.selectbox(
        "Calculation Model",
        ["Reducing Balance EMI", "Flat Interest"],
    )

    if st.button("Calculate Loan", type="primary"):
        if model == "Reducing Balance EMI":
            result = calculate_reducing_emi(principal, rate, tenure)
            payment_label = "Monthly EMI"
            payment = result["monthly_emi"]
        else:
            result = calculate_flat_interest_loan(principal, rate, tenure)
            payment_label = "Monthly Payment"
            payment = result["monthly_payment"]

        a, b, c = st.columns(3)
        a.metric(payment_label, f"₹{payment:,.2f}")
        b.metric("Total Interest", f"₹{result['total_interest']:,.2f}")
        c.metric("Total Payable", f"₹{result['total_payable']:,.2f}")

with tab2:
    st.subheader("Recurring Deposit Calculator")

    col1, col2, col3 = st.columns(3)
    with col1:
        installment = st.number_input("Contribution (₹)", min_value=1.0, value=5000.0, step=500.0)
    with col2:
        rd_rate = st.number_input("Annual Interest Rate (%)", min_value=0.0, value=7.5, step=0.25)
    with col3:
        duration = st.number_input("Duration (Months)", min_value=1, value=12, step=1)

    frequency = st.selectbox("Contribution Frequency", ["MONTHLY", "WEEKLY", "DAILY"])

    if st.button("Calculate RD", type="primary"):
        result = calculate_rd_maturity(
            installment,
            rd_rate,
            duration,
            frequency,
        )

        a, b, c = st.columns(3)
        a.metric("Total Invested", f"₹{result['total_invested']:,.2f}")
        b.metric("Maturity Amount", f"₹{result['maturity_amount']:,.2f}")
        c.metric("Estimated Returns", f"₹{result['estimated_returns']:,.2f}")

st.divider()
st.caption("Educational portfolio project — verify calculations against the terms of the applicable financial product.")
