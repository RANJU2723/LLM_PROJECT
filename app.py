import streamlit as st
from groq import Groq

st.set_page_config(page_title="myapp_llm",layout="centered")

st.title("AI Interview Assistent")

st.caption("Launched by Ranjitha P")

st.sidebar.title("Menu")

page = st.sidebar.radio(
    "Choose Page",
    ["🏠 Page Info", "👤 Profile"]
)

if page == "🏠 Page Info":
    st.title("AI Interview Assistant")

    st.subheader("About This Application")

    st.write("""
    AI Interview Assistant is an AI-powered web application
    designed to help students and job seekers prepare for
    technical interviews.

    This application generates frequently asked interview
    questions along with their answers based on the selected
    job role and difficulty level.

    ### Features:
    - Supports multiple technical job roles.
    - Provides Beginner, Intermediate and Advanced levels.
    - Generates interview questions and answers.
    - Allows users to select the number of questions.
    - Uses different AI models to generate responses.

    ### Technologies Used:
    - Python
    - Streamlit
    - Groq API
    - Large Language Models (LLM)

    ### Objective:
    To help students improve their technical knowledge,
    build confidence and prepare effectively for job interviews.

    ### Developed By:
    Ranjitha P
    """)

elif page == "👤 Profile":
    st.title("Student Profile")
    st.write("Name: Ranjitha P")
    st.write("Technical Skill: python,java,html,etc")
    st.write("Language:english,kannada")       
    st.write("USN: 1SV25AI402")
    st.write("Project: AI Interview Assistant")
    st.write("Department: Artificial Intelligence and Machine Learning")
    st.write("College: Shridevi Institute of Engineering")
    st.write("Year: 3rd Year")
    st.write("CGPA: Your CGPA")
    st.write("Project: AI Interview Assistant")


st.caption("This application generates Questions and answers for interviews")

role=st.selectbox("Job role",["Python developer","ML developer","Data Analyst","Software Engineer","Devops Engineer","Network Engineer"])

Difficulty=st.selectbox("Difficulty",["Beginner","Intermediate","Advanced"])

mymodel=st.selectbox("Model",["qwen/qwen3.8-27b","openai/gpt-oss-120b","openai/gpt-oss-20b"])

nq=st.slider("Number of Questions",1,10,1)

key=st.secrets['GROQ_API_KEY']

prompt = "Give +nq+ Frequently asked Interview Questions with Answers for the job role" + role + "with" + Difficulty + " Difficulty level"

client=Groq(api_key=key)

if st.button("Generate"):
  response=client.chat.completions.create(
    model=mymodel,
    messages=[
      {
        "role":"system",
        "content":"You are an expert and experiecnced Technical interviewer"
      },
      {
        "role":"user",
        "content":prompt
      }],
    temperature=0.3
  )

  st.write(response.choices[0].message.content)
 
st.caption("Powered by Github and Streamlit")



