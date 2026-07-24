import streamlit as st
from utils.rag_engine import ask_report
from utils.ai_summary import generate_summary
from utils.chart_engine import generate_smart_charts
from utils.data_loader import load_data, clean_data
from utils.kpi import detect_columns
from utils.data_profiler import profile_data
from utils.smart_kpis import calculate_smart_kpis

# ==========================
# Page Config
# ==========================

st.set_page_config(
    page_title="Financial AI Analyzer",
    page_icon="📊",
    layout="wide"
)


# ==========================
# Title
# ==========================

st.title("📊 Financial AI Analyzer")

st.markdown("""
### AI-Powered Financial Intelligence Platform

Upload any **CSV** or **Excel** report and let AI automatically:

- 📊 Analyze your data
- 📈 Generate KPIs
- 📉 Build interactive dashboards
- 🤖 Produce AI business insights
- 💬 Answer questions about your report
""")


# ==========================
# Upload File
# ==========================

uploaded_file = st.file_uploader(
    "Upload Financial Report",
    type=["csv", "xlsx"]
)



# ==========================
# Process File
# ==========================

if uploaded_file is not None:


    # ==========================
    # Load Data
    # ==========================

    df = load_data(uploaded_file)

    df = clean_data(df)



    # ==========================
    # AI Understanding
    # ==========================

    detected = detect_columns(df)

    smart = calculate_smart_kpis(
        df,
        detected
    )

    profile = profile_data(
        df,
        detected
    )

    st.success("✅ Report Loaded Successfully")

    # ==========================
    # AI Column Detection
    # ==========================

    st.subheader("🤖 AI Column Detection")
    st.write(detected)

    # ==========================
    # AI Data Profiling
    # ==========================

    st.subheader("🧠 AI Data Profiling")
    st.json(profile)

    # ==========================
    # Data Preview
    # ==========================

    st.subheader("📄 Data Preview")
    st.dataframe(df)

    # ==========================
    # Dataset Information
    # ==========================

    st.subheader("📋 Dataset Information")

    col1, col2, col3 = st.columns(3)

    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Missing Values", df.isnull().sum().sum())

    # ==========================
    # Smart Business KPIs
    # ==========================

    st.markdown("---")
    st.header("📊 Smart Business KPIs")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "💰 Revenue",
        f"${smart.get('Total Revenue',0):,.2f}"
    )

    col2.metric(
        "📈 Profit",
        f"${smart.get('Total Profit',0):,.2f}"
    )

    col3.metric(
        "📊 Profit Margin",
        f"{smart.get('Profit Margin',0):.2f}%"
    )

    col4.metric(
        "🛒 Avg Order",
        f"${smart.get('Average Order Value',0):,.2f}"
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "📦 Transactions",
        smart.get("Transactions",0)
    )

    col2.metric(
        "🛍 Quantity",
        smart.get("Quantity Sold",0)
    )

    col3.metric(
        "⭐ Avg Rating",
        f"{smart.get('Average Rating',0):.2f}"
    )

    col4.metric(
        "🏆 Best Branch",
        smart.get("Best Branch","-")
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "🏙 Best City",
        smart.get("Best City","-")
    )

    col2.metric(
        "🥇 Best Product",
        smart.get("Best Product","-")
    )

    col3.metric(
        "💳 Payment",
        smart.get("Most Used Payment","-")
    )

    col4.metric(
        "💵 Revenue / Unit",
        f"${smart.get('Revenue Per Unit',0):.2f}"
    )

    # ==========================
    # AI Smart Dashboard
    # ==========================

    st.markdown("---")

    generate_smart_charts(
        df,
        detected
    )

    # ==========================
    # AI Executive Summary
    # ==========================

    st.markdown("---")

    st.header("🤖 AI Executive Business Summary")

    summary = generate_summary(
        df,
        detected
    )

    st.markdown(summary)

    # ==========================
    # Chat With Report
    # ==========================

    st.markdown("---")

    st.header("💬 Ask Your Report")

    question = st.text_input(
        "Ask anything about your report"
    )

    if question:

        with st.spinner("Gemini is analyzing your report..."):

            answer = ask_report(
                df,
                detected,
                question
            )

        st.success(answer)