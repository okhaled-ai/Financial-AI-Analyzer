import pandas as pd


def load_data(uploaded_file):
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)

    elif uploaded_file.name.endswith(".xlsx"):
        df = pd.read_excel(uploaded_file)

    else:
        raise ValueError("Unsupported file format.")

    return df


def clean_data(df):
    df = df.drop_duplicates()
    df = df.dropna(how="all")
    df.columns = df.columns.str.strip()

    return df