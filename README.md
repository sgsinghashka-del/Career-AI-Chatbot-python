 **Career AI Platform**

AI-Powered & Offline Career Guidance System

The Career AI Platform is a full-stack Streamlit-based web application designed to provide career guidance, resume analysis, skill gap analysis, and career path visualization.
It supports two operational modes:

🧠 AI Mode – Powered by OpenAI (LLM-based insights)
⚙️ Offline Mode – Rule-based engine (no internet / no API required)

This makes the platform robust, secure, and deployable even without AI access.

**🚀 Key Features**
👤 User Management
Secure login system
Career level & domain selection
Admin & user roles
Session-based authentication
SQLite database backend

**🤖 AI Career Advisor (Online Mode)**
Personalized career advice using LLMs
Context-aware responses (career level + domain)
Resume analysis using AI
Skill gap analysis with roadmap
Career path generation & visualization

**⚙️ Offline Career Engine (No AI Required)**
Rule-based career guidance
Predefined skill maps for popular roles
Deterministic skill gap analysis
Works without OpenAI API or internet
Ideal for:
Enterprises
Secure environments
Demo & testing setups

**📄 Resume Analyzer**
PDF resume upload
Text extraction
AI-based strengths & gaps analysis (online mode)


**📊 Admin Dashboard**
Total users & chats
Admin vs user metrics
Domain-wise user analytics
Interactive charts (Plotly)
User database viewer


**🎨 Modern UI**
Glossy sky-blue theme

**🏗️ Tech Stack**
Frontend: Streamlit
Backend: Python
Database: SQLite
AI: OpenAI API (optional)
Visualization: Plotly
PDF Parsing: PyPDF
Security: Password hashing (SHA-256)
Environment Management: python-dotenv
Responsive layout
Sidebar navigation
Chat-style interface


**📊 Sample Use Cases**
🎓 Students exploring career paths
💼 Professionals planning career transitions
🏢 Enterprises needing offline career tools
🧪 AI & data science portfolio projects
🔐 Secure/restricted environments


**🔒 Security Notes**
Passwords are hashed using SHA-256
SQLite used for lightweight local storage
.env excluded from version control
No sensitive data stored externally in offline mode

**🔮 Future Enhancements**
Role-based permissions
Resume scoring engine (offline)
Job recommendations
Course recommendations
Multi-language support
Cloud deployment (AWS / Azure)
Vector database for career memory

⭐ If you like this project

Give it a star ⭐ on GitHub and feel free to fork or contribute!
