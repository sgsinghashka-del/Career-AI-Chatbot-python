import streamlit as st
import sqlite3
from datetime import datetime
import hashlib
import pandas as pd
import plotly.express as px

# ======================================================
# PAGE CONFIG
# ======================================================
st.set_page_config(
    page_title="Career AI Platform",
    page_icon="🤖",
    layout="wide"
)

st.set_option("client.showErrorDetails", False)

# ======================================================
# THEME – GLOSSY SKY BLUE
# ======================================================
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #f0f9ff, #e0f2fe);
}
.block-container {
    padding: 2rem;
}
.card {
    background: rgba(255,255,255,0.8);
    backdrop-filter: blur(12px);
    border-radius: 16px;
    padding: 1.4rem;
    box-shadow: 0 10px 30px rgba(2,132,199,0.18);
}
.stButton > button {
    background: linear-gradient(135deg,#38bdf8,#7dd3fc);
    color: white;
    border-radius: 12px;
    border: none;
    font-weight: 600;
    padding: 0.6rem 1.4rem;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#0284c7,#38bdf8);
}
[data-testid="stSidebar"] * {
    color: white;
}
h1,h2,h3 {
    color: #0284c7;
}
</style>
""", unsafe_allow_html=True)

# ======================================================
# DATABASE
# ======================================================
conn = sqlite3.connect("career_ai.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE,
    password TEXT,
    career_level TEXT,
    domain TEXT,
    is_admin INTEGER DEFAULT 0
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
# HELPERS
# ======================================================
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def save_chat(user_id, role, message):
    cursor.execute("""
    INSERT INTO chats (user_id, role, message, timestamp)
    VALUES (?, ?, ?, ?)
    """, (user_id, role, message, datetime.now()))
    conn.commit()

# ======================================================
# SESSION
# ======================================================
if "user" not in st.session_state:
    st.session_state.user = None

# ======================================================
# LOGIN
# ======================================================
ADMIN_EMAIL = "admin@careerai.com"
ADMIN_PASSWORD = "admin123"

if not st.session_state.user:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.title("🤖 Career AI Platform")
    st.subheader("Secure Career Intelligence System")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    career_level = st.selectbox(
        "Career Level",
        ["Student", "Fresher", "Junior Professional", "Mid-Level Professional", "Senior Professional", "Career Switcher"]
    )

    domain = st.selectbox(
        "Domain",
        ["IT", "Data Science", "AI / ML", "HR", "Finance", "Marketing", "Healthcare", "Operations", "Sales"]
    )

    if st.button("Login"):
        hashed = hash_password(password)

        is_admin = 1 if email == ADMIN_EMAIL and password == ADMIN_PASSWORD else 0

        cursor.execute("""
        INSERT OR IGNORE INTO users (email, password, career_level, domain, is_admin)
        VALUES (?, ?, ?, ?, ?)
        """, (email, hashed, career_level, domain, is_admin))

        cursor.execute("""
        UPDATE users
        SET password=?, career_level=?, domain=?, is_admin=?
        WHERE email=?
        """, (hashed, career_level, domain, is_admin, email))

        conn.commit()

        cursor.execute("""
        SELECT id, email, career_level, domain, is_admin
        FROM users WHERE email=?
        """, (email,))
        user = cursor.fetchone()

        if user:
            st.session_state.user = user
            st.rerun()
        else:
            st.error("Login failed")

    st.markdown("</div>", unsafe_allow_html=True)
    st.stop()

# ======================================================
# USER INFO
# ======================================================
user_id, email, career_level, domain, is_admin = st.session_state.user

# ======================================================
# SIDEBAR
# ======================================================
st.sidebar.title("👤 Profile")
st.sidebar.write(email)
st.sidebar.write(career_level)
st.sidebar.write(domain)
st.sidebar.write("🛡 Admin" if is_admin else "👤 User")

pages = ["💬 Career Advice", "🔍 Skill Gap Analysis"]
if is_admin:
    pages.append("📊 Admin Dashboard")

page = st.sidebar.radio("Navigation", pages)

if st.sidebar.button("Logout"):
    st.session_state.user = None
    st.rerun()

# ======================================================
# CAREER ADVICE
# ======================================================
if page == "💬 Career Advice":
    st.title("🤖 Career Advisor")

    question = st.chat_input("Ask career or skill questions")

    if question:
        save_chat(user_id, "user", question)
        st.chat_message("user").write(question)

        response = f"""
### 🎯 Career Guidance

**Level:** {career_level}  
**Domain:** {domain}

**Next Steps**
- Strengthen fundamentals
- Build 3–5 projects
- Improve communication & leadership
- Optimize resume & LinkedIn
- Prepare interviews

_Offline Rule-Based Engine_
"""
        save_chat(user_id, "assistant", response)
        st.chat_message("assistant").write(response)

# ======================================================
# SKILL GAP ANALYSIS
# ======================================================
if page == "🔍 Skill Gap Analysis":
    st.title("🔍 Skill Gap Analysis")

    target_role = st.selectbox(
        "Target Role",
        ["Data Analyst", "Data Scientist", "Backend Developer", "HR Analyst", "Marketing Analyst"]
    )

    current_skills = st.text_area("Your Skills (comma-separated)")

    if st.button("Analyze"):
        skills_map = {
            "Data Analyst": ["Python", "SQL", "Excel", "Power BI", "Statistics"],
            "Data Scientist": ["Python", "Machine Learning", "SQL", "Statistics"],
            "Backend Developer": ["Python", "Django", "APIs", "Databases", "Git"],
            "HR Analyst": ["Excel", "HR Analytics", "Power BI"],
            "Marketing Analyst": ["SEO", "Analytics", "Excel", "SQL"]
        }

        required = skills_map[target_role]
        user_skills = [s.strip().lower() for s in current_skills.split(",") if s.strip()]
        missing = [s for s in required if s.lower() not in user_skills]

        col1, col2 = st.columns(2)
        col1.metric("Required Skills", len(required))
        col2.metric("Missing Skills", len(missing))

        st.markdown("### ❌ Missing Skills")
        st.write(missing if missing else "No gaps 🎉")

# ======================================================
# ADMIN DASHBOARD
# ======================================================
if page == "📊 Admin Dashboard" and is_admin:
    st.title("📊 Admin Dashboard")

    users_df = pd.read_sql("SELECT * FROM users", conn)
    chats_df = pd.read_sql("SELECT * FROM chats", conn)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Users", users_df.shape[0])
    col2.metric("Admins", users_df["is_admin"].sum())
    col3.metric("Total Chats", chats_df.shape[0])

    domain_chart = users_df["domain"].value_counts().reset_index()
    domain_chart.columns = ["Domain", "Users"]

    fig = px.bar(
        domain_chart,
        x="Domain",
        y="Users",
        color="Domain",
        color_discrete_sequence=["#38bdf8", "#7dd3fc", "#0284c7"]
    )

    fig.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#0284c7")
    )

    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(users_df, use_container_width=True)
