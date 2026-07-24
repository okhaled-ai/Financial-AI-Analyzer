import pandas as pd


def answer_question(df, question):

    q = question.lower()

    # ==========================
    # Total Revenue
    # ==========================

    if "total revenue" in q or "اجمالي المبيعات" in q:

        if "Total" in df.columns:
            revenue = df["Total"].sum()
            return {
                "found": True,
                "answer": f"Total Revenue = ${revenue:,.2f}"
            }

    # ==========================
    # Total Profit
    # ==========================

    if "profit" in q or "الربح" in q:

        if "gross income" in df.columns:
            profit = df["gross income"].sum()

            return {
                "found": True,
                "answer": f"Total Profit = ${profit:,.2f}"
            }

    # ==========================
    # Transactions
    # ==========================

    if "transactions" in q or "عدد العمليات" in q:

        return {
            "found": True,
            "answer": f"Transactions = {len(df)}"
        }

    return {
        "found": False
    }