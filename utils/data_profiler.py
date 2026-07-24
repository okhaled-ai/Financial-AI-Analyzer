import pandas as pd


def profile_data(df, detected):

    rows = df.shape[0]
    columns = df.shape[1]

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = df.select_dtypes(
        include="object"
    ).columns.tolist()


    report = {
        "rows": rows,
        "columns": columns,
        "numeric_columns": numeric_columns,
        "categorical_columns": categorical_columns,
        "detected_revenue": detected.get("revenue"),
        "detected_profit": detected.get("profit"),
        "detected_quantity": detected.get("quantity"),
        "detected_date": detected.get("date")
    }


    return report