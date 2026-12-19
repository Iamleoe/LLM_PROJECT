import streamlit as st
import groq
st.set_page_config(page_title = "myapp_llm" , layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launched by Eileen prasad")
st.caption("This application will generates questions and answers for inteerviews")
role = st.selectbox("Job role",["python developer","ML developer","Data analyst","Software engineer","Devops engineer"])
role = st.selectbox("Difficulty",["Beignner","inter mediate","Advance"])
model = st.selectbox("Model",["qwen/qwen3.8-27b","openai/gpt-oss-safeguard-20b","openai/gpt-oss-120b"])
key = st.secreats['GROQ_API_KEY']
