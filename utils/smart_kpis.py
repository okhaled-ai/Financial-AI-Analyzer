import pandas as pd


def calculate_smart_kpis(df, detected):

    revenue_col = detected.get("revenue")
    profit_col = detected.get("profit")
    quantity_col = detected.get("quantity")
    rating_col = detected.get("rating")
    branch_col = detected.get("branch")
    city_col = detected.get("city")
    category_col = detected.get("category")
    payment_col = detected.get("payment")

    kpis = {}

    if revenue_col:
        total_revenue = df[revenue_col].sum()
        kpis["Total Revenue"] = total_revenue
        kpis["Average Order Value"] = total_revenue / len(df)

    if profit_col:
        total_profit = df[profit_col].sum()
        kpis["Total Profit"] = total_profit

        if revenue_col and total_revenue > 0:
            kpis["Profit Margin"] = (total_profit / total_revenue) * 100

    if quantity_col:
        total_qty = df[quantity_col].sum()
        kpis["Quantity Sold"] = total_qty

        if revenue_col and total_qty > 0:
            kpis["Revenue Per Unit"] = total_revenue / total_qty

    kpis["Transactions"] = len(df)

    if rating_col:
        kpis["Average Rating"] = df[rating_col].mean()

    if branch_col and revenue_col:
        kpis["Best Branch"] = (
            df.groupby(branch_col)[revenue_col]
            .sum()
            .idxmax()
        )

    if city_col and revenue_col:
        kpis["Best City"] = (
            df.groupby(city_col)[revenue_col]
            .sum()
            .idxmax()
        )

    if category_col and revenue_col:
        kpis["Best Product"] = (
            df.groupby(category_col)[revenue_col]
            .sum()
            .idxmax()
        )

    if payment_col:
        kpis["Most Used Payment"] = (
            df[payment_col]
            .value_counts()
            .idxmax()
        )

    return kpis