

import streamlit as st
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

# 🔑 API Key
os.environ["GOOGLE_API_KEY"] = "AIzaSyC6PceuFFYSX1z4KDXvpQwGSqDtagFYFfs"

# 🤖 AI Model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7
)

# 🎨 Page Config
st.set_page_config(page_title="AI Loan Advisor", layout="wide")

# 🧠 Title
st.title("💰 AI Loan Advisor")
st.markdown("Get smart loan advice, EMI calculation & eligibility check")

# ---------------------------
# 🧾 Sidebar (User Details)
# ---------------------------
st.sidebar.header("📊 Enter Your Details")

income = st.sidebar.number_input("Monthly Income (₹)", 10000, 500000, 30000)
age = st.sidebar.number_input("Age", 18, 60, 25)
credit_score = st.sidebar.slider("Credit Score", 300, 900, 700)
loan_type = st.sidebar.selectbox(
    "Loan Type",
    ["Home Loan", "Personal Loan", "Car Loan", "Education Loan"]
)

# ---------------------------
# 💸 EMI Calculator
# ---------------------------
st.subheader("📉 EMI Calculator")

col1, col2, col3 = st.columns(3)

with col1:
    loan_amount = st.number_input("Loan Amount (₹)", 10000, 10000000, 500000)

with col2:
    interest_rate = st.number_input("Interest Rate (%)", 1.0, 20.0, 8.5)

with col3:
    tenure = st.number_input("Tenure (Years)", 1, 30, 5)

# EMI Formula
monthly_rate = interest_rate / (12 * 100)
months = tenure * 12

if st.button("Calculate EMI"):
    emi = (loan_amount * monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
    st.success(f"💰 Your EMI is ₹ {round(emi, 2)} per month")

# ---------------------------
# ✅ Eligibility Checker
# ---------------------------
st.subheader("✅ Loan Eligibility")

if st.button("Check Eligibility"):
    if income > 25000 and credit_score > 650 and age > 21:
        st.success("🎉 You are likely eligible for the loan!")
    else:
        st.warning("⚠️ You may face difficulty getting a loan.")

# ---------------------------
# 🤖 AI Loan Advisor Chat
# ---------------------------
st.subheader("🤖 Ask AI Loan Advisor")

user_input = st.text_area("Ask your question (e.g. Which loan is best for me?)")

if st.button("Get AI Advice"):
    if user_input:
        try:
            prompt = f"""
            You are a professional loan advisor in India.

            User Details:
            - Income: ₹{income}
            - Age: {age}
            - Credit Score: {credit_score}
            - Loan Type: {loan_type}

            Question: {user_input}

            Give practical, simple, and personalized advice.
            Suggest best loan options, risks, and tips.
            """

            response = llm.invoke([
                HumanMessage(content=prompt)
            ])

            st.markdown("### 🧠 AI Advice")
            st.write(response.content)

        except Exception as e:
            st.error(f"Error: {str(e)}")