import os
import sqlite3
import streamlit as st
from datetime import datetime
from dotenv import load_dotenv
from openai import OpenAI
from pypdf import PdfReader
import plotly.express as px
import pandas as pd

# ======================================================
# ENV SETUP
# ======================================================
load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")
ENV = os.getenv("ENV", "prod")

if not API_KEY:
    st.error("❌ OPENAI_API_KEY not found")
    st.stop()

client = OpenAI(api_key=API_KEY)

if ENV == "dev":
    st.write("DEBUG MODE ENABLED")

# ======================================================
# PAGE CONFIG
# ======================================================
st.set_page_config("Career AI Platform", "🤖", layout="wide")

# ======================================================
# DATABASE
# ======================================================
conn = sqlite3.connect("career_ai.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE,
    career_level TEXT,
    domain TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS chats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    role TEXT,
    message TEXT,
    timestamp TEXT
)
""")
conn.commit()

# ======================================================
# SESSION
# ======================================================
if "user" not in st.session_state:
    st.session_state.user = None

# ======================================================
# LOGIN
# ======================================================
if not st.session_state.user:
    st.title("🔐 Career AI Login")

    email = st.text_input("Email")
    career_level = st.selectbox("Career Level", [
        "Student", "Fresher", "Junior Professional",
        "Mid-Level Professional", "Senior Professional"
    ])
    domain = st.selectbox("Domain", [
        "IT", "HR", "Finance", "Marketing", "Data Science"
    ])

    if st.button("Login"):
        cursor.execute("""
        INSERT OR IGNORE INTO users (email, career_level, domain)
        VALUES (?, ?, ?)
        """, (email, career_level, domain))
        conn.commit()

        cursor.execute("SELECT * FROM users WHERE email=?", (email,))
        st.session_state.user = cursor.fetchone()
        st.rerun()

    st.stop()

# ======================================================
# USER INFO
# ======================================================
user_id, email, career_level, domain = st.session_state.user

st.sidebar.title("👤 Profile")
st.sidebar.write(email)
st.sidebar.write(career_level)
st.sidebar.write(domain)

page = st.sidebar.radio("Navigation", [
    "💬 Career Chatbot",
    "📄 Resume Analyzer",
    "🔍 Skill Gap Analysis",
    "📈 Career Path Visualization"
])

if st.sidebar.button("Logout"):
    st.session_state.user = None
    st.rerun()

# ======================================================
# HELPERS
# ======================================================
def save_chat(role, message):
    cursor.execute("""
    INSERT INTO chats (user_id, role, message, timestamp)
    VALUES (?, ?, ?, ?)
    """, (user_id, role, message, datetime.now()))
    conn.commit()

def extract_resume_text(uploaded_file):
    reader = PdfReader(uploaded_file)
    return "\n".join([page.extract_text() for page in reader.pages if page.extract_text()])

# ======================================================
# CHATBOT
# ======================================================
if page == "💬 Career Chatbot":
    st.title("🤖 Career AI Assistant")

    cursor.execute("SELECT role, message FROM chats WHERE user_id=?", (user_id,))
    for role, msg in cursor.fetchall():
        with st.chat_message(role):
            st.write(msg)

    user_input = st.chat_input("Ask about careers, skills, jobs...")

    if user_input:
        save_chat("user", user_input)
        with st.chat_message("user"):
            st.write(user_input)

        prompt = f"""
You are an expert AI Career Advisor.

User:
- Level: {career_level}
- Domain: {domain}

Question: {user_input}

Give actionable career advice.
"""

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7
            )
            reply = response.choices[0].message.content
        except:
            reply = "⚠️ AI service temporarily unavailable."

        save_chat("assistant", reply)
        with st.chat_message("assistant"):
            st.write(reply)

# ======================================================
# RESUME ANALYZER
# ======================================================
if page == "📄 Resume Analyzer":
    st.title("📄 Resume Analyzer (AI-Powered)")

    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

    if uploaded_file:
        resume_text = extract_resume_text(uploaded_file)

        with st.spinner("Analyzing resume..."):
            prompt = f"""
Analyze this resume for a {career_level} in {domain}.

Tasks:
1. Identify key skills
2. Strengths
3. Missing skills
4. Career recommendations

Resume Text:
{resume_text[:4000]}
"""

            try:
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.6
                )
                result = response.choices[0].message.content
                st.success("Resume Analysis Complete")
                st.markdown(result)
            except:
                st.error("AI service unavailable")

# ======================================================
# SKILL GAP ANALYSIS
# ======================================================
if page == "🔍 Skill Gap Analysis":
    st.title("🔍 Skill Gap Analysis")

    target_role = st.text_input("Target Role")
    skills = st.text_area("Your Skills (comma-separated)")

    if st.button("Analyze"):
        prompt = f"""
User Level: {career_level}
Domain: {domain}
Target Role: {target_role}
Current Skills: {skills}

Provide skill gap analysis and roadmap.
"""

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.6
            )
            st.markdown(response.choices[0].message.content)
        except:
            st.error("AI unavailable")

# ======================================================
# CAREER PATH VISUALIZATION
# ======================================================
if page == "📈 Career Path Visualization":
    st.title("📈 Career Path Visualization")

    target_role = st.text_input("🎯 Target Career Role")

    if st.button("Generate Career Path"):
        prompt = f"""
Create a step-by-step career path for a {career_level} in {domain}
aiming to become a {target_role}.

Return only a numbered list of roles.
"""

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.4
            )

            steps = response.choices[0].message.content.split("\n")
            steps = [s.strip("0123456789. ") for s in steps if s.strip()]

            df = pd.DataFrame({
                "Step": list(range(1, len(steps) + 1)),
                "Role": steps
            })

            fig = px.line(
                df,
                x="Step",
                y="Role",
                markers=True,
                title="Career Progression Path"
            )

            st.plotly_chart(fig, use_container_width=True)

        except:
            st.error("AI unavailable")
