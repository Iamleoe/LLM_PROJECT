import streamlit as st
from groq import Groq
st.set_page_config(page_title = "myapp_llm" , layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launched by Eileen prasad")
st.caption("This application will generates questions and answers for inteerviews")
role = st.selectbox("Job role",["python developer","ML developer","Data analyst","Software engineer","Devops engineer"])
difficulty = st.selectbox("Difficulty",["Beignner","inter mediate","Advance"])
mymodel = st.selectbox("Model",["qwen/qwen3.8-27b","openai/gpt-oss-safeguard-20b","openai/gpt-oss-120b"])
num_questions = st.slider(
    "Number of interview questions", 
    min_value=1, 
    max_value=10, 
    value=5
)
key = st.secrets['GROQ_API_KEY']
prompt = "Give 5 Frequently asked Interview questions with answers for the job role" + role + "with" + difficulty + "difficulty level"
client = Groq(api_key = key)
if st.button("Generate"):
  response = client.chat.completions.create(
                          model = mymodel,
                          messages = [
                            {
                              "role" : "system",
                              "content" : "You are an expert and experienced Technical Interviewer"
                            },
                            {
                              "role" : "user",
                              "content" : prompt
                            } ],
    temperature = 0.3
  )
  st.write(response.choices[0].message.content)
