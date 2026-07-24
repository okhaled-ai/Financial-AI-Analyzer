def detect_columns(df):
    
    columns = {col.lower(): col for col in df.columns}

    detected = {}

    keywords = {
        "revenue": [
            "total",
            "revenue",
            "sales",
            "amount"
        ],

        "profit": [
            "profit",
            "gross income",
            "income"
        ],

        "quantity": [
            "quantity",
            "qty"
        ],

        "date": [
            "date",
            "order date"
        ],

        "rating": [
            "rating",
            "rate",
            "score"
        ],

        "branch": [
            "branch"
        ],

        "city": [
            "city"
        ],

        "category": [
            "product line",
            "category",
            "product"
        ],

        "payment": [
            "payment",
            "payment method"
        ],

        "customer": [
            "customer type",
            "customer"
        ],

        "gender": [
            "gender"
        ]
    }

    for field, words in keywords.items():

        detected[field] = None

        for word in words:

            for key, original in columns.items():

                if word in key:

                    detected[field] = original
                    break

            if detected[field]:
                break

    return detected