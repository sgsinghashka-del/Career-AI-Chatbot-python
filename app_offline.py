import streamlit as st
import sqlite3
from datetime import datetime

# ----------------------------
# Page config
# ----------------------------
st.set_page_config("Career AI (Offline)", "🤖", layout="wide")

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
# Session
# ----------------------------
if "user" not in st.session_state:
    st.session_state.user = None

# ----------------------------
# LOGIN
# ----------------------------
if not st.session_state.user:
    st.title("🔐 Career AI Login (Offline Mode)")

    email = st.text_input("Email")
    career_level = st.selectbox("Career Level", ["Student", "Fresher", "Experienced"])
    domain = st.selectbox("Domain", ["IT", "HR", "Finance", "Marketing", "Data Science"])

    if st.button("Login"):
        cursor.execute(
            "INSERT OR IGNORE INTO users (email, career_level, domain) VALUES (?, ?, ?)",
            (email, career_level, domain)
        )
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
    ["💬 Career Advice", "🔍 Skill Gap Analysis"]
)

if st.sidebar.button("Logout"):
    st.session_state.user = None
    st.rerun()

# ----------------------------
# Helper
# ----------------------------
def save_chat(role, message):
    cursor.execute(
        "INSERT INTO chats (user_id, role, message, timestamp) VALUES (?, ?, ?, ?)",
        (user_id, role, message, datetime.now())
    )
    conn.commit()

# ----------------------------
# Career Advice (Rule-Based)
# ----------------------------
if page == "💬 Career Advice":
    st.title("🤖 Career Advisor (Offline)")

    question = st.chat_input("Ask about career paths or skills")

    if question:
        save_chat("user", question)
        st.chat_message("user").write(question)

        response = f"""
### Career Guidance (Offline Mode)

**Career Level:** {career_level}  
**Domain:** {domain}

**Suggested Next Steps:**
- Improve domain-specific fundamentals
- Build 2–3 practical projects
- Strengthen communication and problem-solving skills
- Create a strong GitHub & resume

This response is generated using rule-based logic.
"""

        save_chat("assistant", response)
        st.chat_message("assistant").write(response)

# ----------------------------
# Skill Gap Analysis (Rule-Based)
# ----------------------------
if page == "🔍 Skill Gap Analysis":
    st.title("🔍 Skill Gap Analysis (Offline)")

    target_role = st.text_input("Target Job Role")
    current_skills = st.text_area("Your Current Skills (comma-separated)")

    if st.button("Analyze Skill Gap"):
        required_skills = {
            "Data Analyst": ["Python", "SQL", "Excel", "Statistics", "Power BI"],
            "Backend Developer": ["Python", "Django", "APIs", "Databases", "Git"]
        }

        role_skills = required_skills.get(target_role, [])
        user_skills = [s.strip().lower() for s in current_skills.split(",")]

        missing = [s for s in role_skills if s.lower() not in user_skills]

        st.success("Skill Gap Analysis Complete")

        st.markdown("### ✅ Skills You Have")
        st.write(user_skills if user_skills else "None")

        st.markdown("### ❌ Missing Skills")
        st.write(missing if missing else "No major gaps")

        st.markdown("### 📘 Learning Roadmap")
        st.write("Focus on missing skills and build projects.")