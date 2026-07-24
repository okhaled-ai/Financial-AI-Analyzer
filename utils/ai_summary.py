def generate_summary(df, detected):
    
    revenue_col = detected.get("revenue")
    profit_col = detected.get("profit")


    summary = {}

    # ==========================
    # Revenue Analysis
    # ==========================

    if revenue_col:

        total_revenue = df[revenue_col].sum()

        summary["total_revenue"] = total_revenue

    else:

        total_revenue = 0



    # ==========================
    # Profit Analysis
    # ==========================

    if profit_col:

        total_profit = df[profit_col].sum()

    else:

        total_profit = 0



    # ==========================
    # Product Insight
    # ==========================

    product_col = None


    for col in df.columns:

        if "product" in col.lower():

            product_col = col
            break



    if product_col and revenue_col:

        best_product = (
            df.groupby(product_col)[revenue_col]
            .sum()
            .idxmax()
        )

    else:

        best_product = "Not available"



    # ==========================
    # Branch Insight
    # ==========================

    if "Branch" in df.columns and revenue_col:

        best_branch = (
            df.groupby("Branch")[revenue_col]
            .sum()
            .idxmax()
        )

    else:

        best_branch = "Not available"



    # ==========================
    # Payment Insight
    # ==========================

    if "Payment" in df.columns:

        popular_payment = (
            df["Payment"]
            .value_counts()
            .idxmax()
        )

    else:

        popular_payment = "Not available"



    # ==========================
    # Generate Report
    # ==========================

    report = f"""
# 🤖 AI Executive Business Summary


## 📊 Overall Performance

The business generated:

💰 Total Revenue:
**${total_revenue:,.2f}**

💵 Total Profit:
**${total_profit:,.2f}**



## 🏆 Business Highlights


🥇 Best Performing Product:

**{best_product}**


🏢 Best Performing Branch:

**{best_branch}**


💳 Most Used Payment Method:

**{popular_payment}**



## 💡 Strategic Recommendations


• Increase investment in high-performing products.

• Optimize inventory based on customer demand.

• Focus marketing campaigns on profitable segments.

• Monitor weak-performing areas to improve revenue growth.



## 📈 AI Business Assessment


The analysis indicates that sales performance can be improved by leveraging customer behavior insights, optimizing product strategies, and focusing on high-value business segments.

"""


    return report