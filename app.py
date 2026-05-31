import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="India Scheme Checker", page_icon="🇮🇳")
st.title("🇮🇳 India Government Scheme Checker")
st.subheader("Find all government schemes you are eligible for")

with st.form("user_form"):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Full Name")
        age = st.number_input("Age", min_value=1, max_value=100)
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        state = st.selectbox("State", ["Kerala", "Tamil Nadu", "Karnataka", "Maharashtra", "Delhi", "Uttar Pradesh", "Bihar", "West Bengal", "Rajasthan", "Gujarat"])
    with col2:
        occupation = st.selectbox("Occupation", ["Student", "Farmer", "Salaried Employee", "Self Employed", "Unemployed", "Business Owner"])
        annual_income = st.selectbox("Annual Family Income", ["Below ₹1 Lakh", "₹1-2 Lakh", "₹2-5 Lakh", "₹5-10 Lakh", "Above ₹10 Lakh"])
        caste = st.selectbox("Category", ["General", "OBC", "SC", "ST"])
        education = st.selectbox("Education Level", ["No Formal Education", "Primary", "Secondary", "Graduate", "Post Graduate"])

    submitted = st.form_submit_button("Check My Eligibility")

if submitted:
    with st.spinner("Finding schemes for you..."):
        prompt = f"""
        You are an expert on Indian government schemes at both central and state level.
        
        A person has the following details:
        - Name: {name}
        - Age: {age}
        - Gender: {gender}
        - State: {state}
        - Occupation: {occupation}
        - Annual Family Income: {annual_income}
        - Category: {caste}
        - Education: {education}
        
        List all central and state government schemes this person is eligible for.
        For each scheme provide:
        1. Scheme name
        2. What benefit they get
        3. How to apply
        4. Official website or portal
        
        Be specific, accurate and helpful. Format it clearly.
        """

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3,
        )

        result = response.choices[0].message.content
        st.success("Here are the schemes you are eligible for:")
        st.markdown(result)