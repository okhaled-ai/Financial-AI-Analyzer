import os
from dotenv import load_dotenv
from google import genai

from utils.business_engine import business_statistics
from utils.query_engine import answer_question


# ==========================
# Load API Key
# ==========================

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


# ==========================
# Ask Report
# ==========================

def ask_report(df, detected, question):

    # ==========================
    # Try Python First
    # ==========================

    result = answer_question(
        df,
        question
    )

    if result["found"]:
        return result["answer"]

    # ==========================
    # Build Business Statistics
    # ==========================

    stats = business_statistics(
        df,
        detected
    )

    # ==========================
    # Gemini Prompt
    # ==========================

    prompt = f"""
You are a Senior Financial Consultant working for the executive board of a company.

Below are business statistics extracted from the uploaded report.

Business Statistics:

{stats}

User Question:
{question}

IMPORTANT RULES:

- Think like a CEO business consultant.
- Focus on BUSINESS insights, not individual invoices.
- Never list Invoice IDs unless the user explicitly asks.
- Analyze branches, cities, products, customers, sales trends and profitability.
- Explain strengths.
- Explain weaknesses.
- Identify business risks.
- Identify business opportunities.
- Recommend practical actions.
- Suggest ways to increase revenue.
- Suggest ways to increase profit.
- Suggest ways to reduce costs.
- Keep the answer concise and professional.
- Use bullet points.
- Use ONLY the provided statistics.
- Never invent numbers.
"""

    response = client.models.generate_content(
        model="models/gemini-3.6-flash",
        contents=prompt,
    )

    return response.text