import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()  # MUST be before os.getenv
API_KEY = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=API_KEY)

st.write("DEBUG: App Loaded")
st.write("DEBUG: API Key Loaded:", bool(API_KEY))



import sqlite3
from openai import OpenAI
from datetime import datetime

# ----------------------------
# Load environment variables
# ----------------------------
load_dotenv()
st.write("DEBUG: App Loaded")
st.write("DEBUG: API Key Loaded:", bool(API_KEY))

if not API_KEY:
    st.error("❌ OPENAI_API_KEY not found")
    st.stop()

client = OpenAI(api_key=API_KEY)

# ----------------------------
# Database setup
# ----------------------------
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

# ----------------------------
# Page config
# ----------------------------
st.set_page_config("Career AI", "🤖", layout="wide")

# ----------------------------
# Session
# ----------------------------
if "user" not in st.session_state:
    st.session_state.user = None

# ----------------------------
# LOGIN
# ----------------------------
if not st.session_state.user:
    st.title("🔐 Career AI Login")

    email = st.text_input("Email")
    career_level = st.selectbox("Career Level", ["Student", "Fresher", "Experienced"])
    domain = st.selectbox("Domain", ["IT", "HR", "Finance", "Marketing", "Data Science"])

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

# ----------------------------
# User info
# ----------------------------
user_id, email, career_level, domain = st.session_state.user

st.sidebar.title("👤 Profile")
st.sidebar.write(email)
st.sidebar.write(career_level)
st.sidebar.write(domain)

page = st.sidebar.radio(
    "Navigation",
    ["💬 Chatbot", "🔍 Skill Gap Analysis"]
)

if st.sidebar.button("Logout"):
    st.session_state.user = None
    st.rerun()

# ----------------------------
# Helper functions
# ----------------------------
def save_chat(role, message):
    cursor.execute("""
    INSERT INTO chats (user_id, role, message, timestamp)
    VALUES (?, ?, ?, ?)
    """, (user_id, role, message, datetime.now()))
    conn.commit()

# ----------------------------
# CHATBOT PAGE
# ----------------------------
if page == "💬 Chatbot":
    st.title("🤖 Career AI Assistant")

    cursor.execute(
        "SELECT role, message FROM chats WHERE user_id=?",
        (user_id,)
    )

    for role, msg in cursor.fetchall():
        with st.chat_message(role):
            st.write(msg)

    user_input = st.chat_input("Ask about careers, skills, jobs...")

    if user_input:
        save_chat("user", user_input)

        with st.chat_message("user"):
            st.write(user_input)

        system_prompt = f"""
You are a professional Career Guidance AI.

User Profile:
- Level: {career_level}
- Domain: {domain}

Provide clear advice, job roles, skills, and next steps.
"""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_input}
            ],
            temperature=0.7
        )

        reply = response.choices[0].message.content
        save_chat("assistant", reply)

        with st.chat_message("assistant"):
            st.write(reply)

# ----------------------------
# SKILL GAP ANALYSIS PAGE
# ----------------------------
if page == "🔍 Skill Gap Analysis":
    st.title("🔍 Skill Gap Analysis")

    target_role = st.text_input(
        "🎯 Target Job Role (e.g. Data Analyst, Backend Developer)"
    )

    current_skills = st.text_area(
        "🛠 Your Current Skills (comma-separated)",
        placeholder="Python, SQL, Excel"
    )

    if st.button("Analyze Skill Gap"):
        prompt = f"""
User Profile:
- Career Level: {career_level}
- Domain: {domain}

Target Role: {target_role}
Current Skills: {current_skills}

Tasks:
1. List required skills for the role
2. Identify skills user already has
3. Identify missing skills
4. Provide a learning roadmap

Respond in clear sections.
"""

        with st.spinner("Analyzing skill gap..."):
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a career skill gap expert."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.6
            )

        result = response.choices[0].message.content

        st.success("Skill Gap Analysis Complete")
        st.markdown(result)