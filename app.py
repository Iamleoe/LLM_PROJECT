import streamlit as st
from groq import Groq
st.set_page_config(page_title = "myapp_llm", layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launched by Eileen prasad")
st.caption("This application generates Questions and Answers for Interviews")
with st.sidebar:
    st.title("Menu")

    page = st.radio("Navigation", ["Page Info", "Profile"])

    if page == "Page Info":
        st.subheader("About the Application")
        st.write("AI Interview Assistant generates interview questions and answers based on the selected job role and difficulty level.")

    elif page == "Profile":
        st.subheader("Student Profile")
        st.write("Name: Eileen prasad")
        st.write("USN: 1SV24AI014")
        st.write("Department: AI & ML")
        st.write("CGPA: 8.98")
role = st.selectbox("Job role", ["Python Developer", "ML Developer", "Data Analyst", "Software Engineer", "Network Engineer"])
difficulty = st.selectbox("Difficulty",["Beginner", "Intermediate", "Advanced"])
mymodel = st.selectbox("Model", ["openai/gpt-oss-120b", "openai/gpt-oss-20b", "qwen/qwen3.8-27b"])
no_of_questions = st.slider("Number of Questions", 1, 20, 5)
key = st.secrets['GROQ_API_KEY']
prompt = f"Give {no_of_questions} frequently asked Interview Questions with Answers for the job role {role} with {difficulty} difficulty level."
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
