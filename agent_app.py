import pandas as pd
import streamlit as st
import ollama


# =====================================================
# LOAD DATA
# =====================================================
try:
    work_orders = pd.read_csv("work_orders.csv")
    deals = pd.read_csv("deals.csv")
except Exception as e:
    st.error("CSV files not found. Please run fetch_data.py first.")
    st.stop()


# =====================================================
# BUILD PROMPT
# =====================================================
def build_prompt(question):

    prompt = f"""
You are a senior business intelligence analyst.

Analyze the company data below and answer the question.

WORK ORDERS DATA:
{work_orders.to_string(index=False)}

DEALS DATA:
{deals.to_string(index=False)}

Question:
{question}

Instructions:
- Use only the provided data
- Give clear insights
- Use numbers when possible
- Be concise
- Highlight risks and opportunities if relevant
"""

    return prompt


# =====================================================
# ASK AI (OLLAMA)
# =====================================================
def ask_ai(prompt):

    try:
        response = ollama.chat(
            model="mistral",
            messages=[
                {
                    "role": "system",
                    "content": "You are a professional business data analyst."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]

    except Exception as e:
        return f"AI Error: {str(e)}"


# =====================================================
# STREAMLIT UI
# =====================================================
st.set_page_config(
    page_title="Monday BI Agent",
    layout="centered"
)

st.title("📊 Monday Business Intelligence Agent (Open Source AI)")
st.markdown("Ask questions about deals, revenue, pipeline, or operations.")

# Input box
question = st.text_input("Enter your business question:")

# Buttons
col1, col2, col3 = st.columns(3)

with col1:
    ask_btn = st.button("Ask AI")

with col2:
    weekly_btn = st.button("📄 Weekly Report")

with col3:
    summary_btn = st.button("📊 Executive Summary")


# =====================================================
# HANDLE NORMAL QUESTION
# =====================================================
if ask_btn:

    if question.strip():

        with st.spinner("Analyzing business data..."):

            prompt = build_prompt(question)
            answer = ask_ai(prompt)

        st.success("Answer:")
        st.write(answer)

    else:
        st.warning("Please enter a question.")


# =====================================================
# WEEKLY REPORT MODE
# =====================================================
if weekly_btn:

    weekly_prompt = build_prompt(
        "Generate a weekly business performance report including revenue status, deal pipeline, risks, and opportunities."
    )

    with st.spinner("Generating weekly report..."):

        report = ask_ai(weekly_prompt)

    st.success("📄 Weekly Business Report")
    st.write(report)


# =====================================================
# EXECUTIVE SUMMARY MODE
# =====================================================
if summary_btn:

    summary_prompt = build_prompt(
        "Create an executive summary for founders including KPIs, top deals, delayed projects, risks, and recommendations."
    )

    with st.spinner("Preparing executive summary..."):

        summary = ask_ai(summary_prompt)

    st.success("📊 Executive Summary")
    st.write(summary)


# =====================================================
# FOOTER
# =====================================================
st.markdown("---")
st.caption("Powered by Open-Source AI (Mistral via Ollama)")