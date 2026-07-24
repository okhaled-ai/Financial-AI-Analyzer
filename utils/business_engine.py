import pandas as pd


def business_statistics(df, detected):

    revenue_col = detected.get("revenue")
    profit_col = detected.get("profit")
    quantity_col = detected.get("quantity")
    category_col = detected.get("category")
    branch_col = detected.get("branch")
    city_col = detected.get("city")
    payment_col = detected.get("payment")

    stats = {}

    # Revenue
    if revenue_col:
        stats["Total Revenue"] = float(df[revenue_col].sum())

    # Profit
    if profit_col:
        stats["Total Profit"] = float(df[profit_col].sum())

    # Quantity
    if quantity_col:
        stats["Quantity Sold"] = int(df[quantity_col].sum())

    # Transactions
    stats["Transactions"] = len(df)

    # Best Product
    if category_col and revenue_col:
        best = (
            df.groupby(category_col)[revenue_col]
            .sum()
            .sort_values(ascending=False)
        )

        stats["Best Product"] = best.index[0]
        stats["Best Product Revenue"] = float(best.iloc[0])

    # Worst Product
    if category_col and revenue_col:
        worst = (
            df.groupby(category_col)[revenue_col]
            .sum()
            .sort_values()
        )

        stats["Worst Product"] = worst.index[0]
        stats["Worst Product Revenue"] = float(worst.iloc[0])

    # Best Branch
    if branch_col and revenue_col:
        branch = (
            df.groupby(branch_col)[revenue_col]
            .sum()
            .sort_values(ascending=False)
        )

        stats["Best Branch"] = branch.index[0]

    # Best City
    if city_col and revenue_col:
        city = (
            df.groupby(city_col)[revenue_col]
            .sum()
            .sort_values(ascending=False)
        )

        stats["Best City"] = city.index[0]

    # Most Used Payment
    if payment_col:
        stats["Most Used Payment"] = (
            df[payment_col]
            .value_counts()
            .idxmax()
        )

    return stats