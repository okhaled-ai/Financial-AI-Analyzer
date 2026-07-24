import plotly.express as px
import streamlit as st
import pandas as pd

def generate_dashboard(df, detected):

    revenue = detected["revenue"]
    date = detected["date"]

    categorical = df.select_dtypes(include="object").columns.tolist()

    ignore = [
        revenue,
        date,
        "Invoice ID",
        "BD Code",
        "Phone"
    ]

    categorical = [
        c for c in categorical
        if c not in ignore
    ]

    st.header("📊 AI Dashboard")

    if date:

        df[date] = pd.to_datetime(df[date])

        revenue_by_date = (
            df.groupby(date)[revenue]
            .sum()
            .reset_index()
        )

        fig = px.line(
            revenue_by_date,
            x=date,
            y=revenue,
            markers=True,
            title="Revenue Trend"
        )

        st.plotly_chart(fig, width="stretch")

    for column in categorical[:4]:

        chart = (
            df.groupby(column)[revenue]
            .sum()
            .sort_values(ascending=False)
            .reset_index()
        )

        fig = px.bar(
            chart,
            x=column,
            y=revenue,
            color=revenue,
            title=f"{revenue} by {column}"
        )

        st.plotly_chart(fig, width="stretch")