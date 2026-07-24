import streamlit as st
import plotly.express as px
import pandas as pd


def generate_smart_charts(df, detected):

    st.header("📊 AI Generated Dashboard")


    revenue_col = detected.get("revenue")
    profit_col = detected.get("profit")
    date_col = detected.get("date")


    # ==========================
    # Revenue Trend
    # ==========================

    if date_col and revenue_col:

        temp = df.copy()

        temp[date_col] = pd.to_datetime(
            temp[date_col]
        )


        revenue_trend = (
            temp.groupby(date_col)[revenue_col]
            .sum()
            .reset_index()
        )


        fig = px.line(
            revenue_trend,
            x=date_col,
            y=revenue_col,
            markers=True,
            title="📈 Revenue Trend Over Time"
        )


        st.plotly_chart(
            fig,
            use_container_width=True,
            key="revenue_trend"
        )



    # ==========================
    # Revenue by Product
    # ==========================

    product_col = None


    for col in df.columns:

        if "product" in col.lower():

            product_col = col
            break



    if product_col and revenue_col:


        product_sales = (
            df.groupby(product_col)[revenue_col]
            .sum()
            .sort_values(
                ascending=False
            )
            .reset_index()
        )


        fig = px.bar(
            product_sales,
            x=product_col,
            y=revenue_col,
            title="🛒 Revenue by Product"
        )


        st.plotly_chart(
            fig,
            use_container_width=True,
            key="revenue_product"
        )



    # ==========================
    # Branch Performance
    # ==========================

    if "Branch" in df.columns and revenue_col:


        branch_sales = (
            df.groupby("Branch")[revenue_col]
            .sum()
            .reset_index()
        )


        fig = px.bar(
            branch_sales,
            x="Branch",
            y=revenue_col,
            title="🏢 Revenue by Branch"
        )


        st.plotly_chart(
            fig,
            use_container_width=True,
            key="branch_performance"
        )



    # ==========================
    # Customer Analysis
    # ==========================

    if "Customer type" in df.columns and revenue_col:


        customer = (
            df.groupby("Customer type")[revenue_col]
            .sum()
            .reset_index()
        )


        fig = px.pie(
            customer,
            names="Customer type",
            values=revenue_col,
            title="👥 Customer Type Analysis"
        )


        st.plotly_chart(
            fig,
            use_container_width=True,
            key="customer_analysis"
        )



    # ==========================
    # Payment Analysis
    # ==========================

    if "Payment" in df.columns:


        payment = (
            df["Payment"]
            .value_counts()
            .reset_index()
        )


        payment.columns = [
            "Payment",
            "Count"
        ]


        fig = px.pie(
            payment,
            names="Payment",
            values="Count",
            title="💳 Payment Methods"
        )


        st.plotly_chart(
            fig,
            use_container_width=True,
            key="payment_analysis"
        )



    # ==========================
    # Profit Analysis
    # ==========================

    if profit_col:


        total_profit = (
            df[profit_col]
            .sum()
        )


        st.metric(
            "💰 Total Profit",
            f"${total_profit:,.2f}"
        )