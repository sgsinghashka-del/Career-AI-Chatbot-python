<div align="center">

# 🚀 Career AI Platform

### Your intelligent career copilot for better decisions, stronger resumes, and clearer next steps.

<p>
  <strong>AI-powered career guidance · Resume analysis · Skill-gap discovery · Career-path visualization</strong>
</p>

<p>
  <a href="https://github.com/sgsinghashka-del/Career-AI-Chatbot"><img src="https://img.shields.io/badge/Repository-GitHub-181717?style=for-the-badge&logo=github" alt="GitHub Repository"></a>
  <a href="https://streamlit.io/"><img src="https://img.shields.io/badge/Built%20with-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Built with Streamlit"></a>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/AI%20Mode-OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI">
  <img src="https://img.shields.io/badge/Offline%20Mode-Available-00A86B?style=for-the-badge" alt="Offline Mode">
</p>

</div>

---

## 🎯 Find the career path that fits you

Career planning should feel less like guessing and more like progressing. **Career AI Platform** turns your career profile, resume, skills, and goals into practical guidance through a focused, chat-style experience.

Whether you are exploring your first role, changing industries, or planning your next promotion, the platform helps you understand **where you are, where you want to go, and what to do next**.

> **Two ways to work:** use OpenAI-powered insights when an API connection is available, or switch to the offline application for a private, deterministic, and internet-independent experience.

<div align="center">

| 💬 Ask | 📄 Analyze | 🔍 Improve | 📈 Plan |
|:---:|:---:|:---:|:---:|
| Get personalized career guidance | Understand your resume | Discover missing skills | Visualize your progression |

</div>

---

## ✨ Product highlights

<table>
<tr>
<td width="50%">

### 🤖 Career AI Assistant
Ask context-aware questions about careers, roles, skills, transitions, and job preparation. Responses are tailored to your selected career level and domain.

</td>
<td width="50%">

### 📄 Resume Analyzer
Upload a PDF resume and receive an AI-assisted review covering key skills, strengths, missing capabilities, and career recommendations.

</td>
</tr>
<tr>
<td width="50%">

### 🔍 Skill Gap Analysis
Enter your target role and current skills to generate a practical gap analysis and an actionable learning roadmap.

</td>
<td width="50%">

### 📈 Career Path Visualization
Generate a step-by-step progression from your current profile toward a target role, then view the path as an interactive Plotly chart.

</td>
</tr>
<tr>
<td width="50%">

### ⚙️ Offline Career Engine
Use `app_offline.py` in environments where internet access or external AI services are unavailable.

</td>
<td width="50%">

### 🗃️ Lightweight User Data
SQLite stores user profiles and chat history locally, making the project simple to run and easy to extend.

</td>
</tr>
</table>

---

## 🖼️ Product tour

The repository currently does not include screenshot assets. To display screenshots here, add the following files under `docs/screenshots/`:

```text
docs/screenshots/
├── login.png
├── career-chatbot.png
├── resume-analyzer.png
├── skill-gap-analysis.png
└── career-path-visualization.png
```

Then use the following sections in this README:

### Login & profile setup

![Career AI login screen](docs/screenshots/login.png)

### Career AI chatbot

![Career AI chatbot](docs/screenshots/career-chatbot.png)

### Resume analyzer

![Resume analyzer](docs/screenshots/resume-analyzer.png)

### Skill-gap analysis

![Skill-gap analysis](docs/screenshots/skill-gap-analysis.png)

### Career-path visualization

![Career-path visualization](docs/screenshots/career-path-visualization.png)

---

## 🧭 How it works

```mermaid
flowchart LR
    A[Create career profile] --> B[Choose AI or offline mode]
    B --> C{Choose a workspace}
    C --> D[Career chatbot]
    C --> E[Resume analyzer]
    C --> F[Skill-gap analysis]
    C --> G[Career-path visualization]
    D --> H[Personalized guidance]
    E --> H
    F --> H
    G --> H
```

### User journey

1. Enter your email, career level, and professional domain.
2. Open the chatbot to ask career-related questions.
3. Upload your resume for structured feedback.
4. Compare your current skills with a target role.
5. Generate a visual career progression path.
6. Return to your saved chat history whenever you need it.

---

## 🧠 AI mode and offline mode

### AI mode — `app.py`

The online application uses the OpenAI API to provide:

- conversational career guidance
- resume analysis
- skill-gap recommendations
- career-path generation

### Offline mode — `app_offline.py`

The offline application is designed for demos, testing, secure environments, and restricted networks. It uses rule-based career guidance and predefined skill maps without requiring an OpenAI API key.

```text
                         ┌──────────────────┐
                         │   Career Profile │
                         └────────┬─────────┘
                                  │
                    ┌─────────────┴─────────────┐
                    │                           │
             ┌──────▼──────┐             ┌──────▼──────┐
             │   AI Mode   │             │ Offline Mode │
             │ OpenAI API  │             │ Rule Engine  │
             └──────┬──────┘             └──────┬──────┘
                    │                           │
                    └─────────────┬─────────────┘
                                  │
             ┌────────────────────▼────────────────────┐
             │ Guidance · Resume · Skills · Career Path │
             └─────────────────────────────────────────┘
```

---

## 🛠️ Built with

| Layer | Technology | Role |
| --- | --- | --- |
| Interface | Streamlit | Responsive web application and navigation |
| Core logic | Python | Application workflow and career features |
| AI | OpenAI API | Context-aware career insights |
| Offline intelligence | Python rule engine | API-free guidance and skill mapping |
| Database | SQLite | Users and chat history |
| Documents | PyPDF | Resume PDF text extraction |
| Visualization | Plotly | Career path charts and analytics |
| Configuration | python-dotenv | Environment variable management |

---

## 📁 Project structure

```text
Career-AI-Chatbot/
├── app.py              # Online AI-powered Streamlit application
├── app_offline.py      # Offline rule-based Streamlit application
├── requirements.txt    # Python dependencies
├── README.md
├── .gitignore
└── career_ai.db        # Created/used by the application at runtime
```

---

## 🚀 Run locally

### Prerequisites

- Python 3.x
- pip
- An OpenAI API key for AI mode

### 1. Clone the project

```bash
git clone https://github.com/sgsinghashka-del/Career-AI-Chatbot.git
cd Career-AI-Chatbot
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

**Windows**

```bash
.venv\Scripts\activate
```

**macOS/Linux**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure AI mode

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
ENV=prod
```

> Never commit your `.env` file or expose your API key in screenshots, logs, or source control.

### 5. Start the application

**AI mode:**

```bash
streamlit run app.py
```

**Offline mode:**

```bash
streamlit run app_offline.py
```

---

## 🧪 Example prompts

Try questions such as:

- `What skills should I learn to become a data analyst?`
- `How can I move from HR into product management?`
- `Create a six-month roadmap for a junior Python developer.`
- `What projects would strengthen my resume for a machine learning role?`

---

## 🔐 Security and privacy

- Keep API keys in environment variables, never in source code.
- Review the data stored in the local SQLite database before sharing the project.
- Do not upload confidential resumes or personally identifiable information to third-party AI services without appropriate consent.
- Treat generated career guidance as a starting point and validate important decisions with a qualified mentor or professional.

---

## 🗺️ Roadmap

- [ ] Role-based permissions and admin controls
- [ ] Offline resume scoring
- [ ] Job and course recommendations
- [ ] Multi-language support
- [ ] Cloud deployment configuration
- [ ] Vector-based career memory
- [ ] Exportable career reports
- [ ] More detailed analytics and progress tracking

---

## 🤝 Contributing

Contributions are welcome. To propose an improvement:

1. Fork the repository.
2. Create a feature branch: `git checkout -b feature/your-improvement`.
3. Commit your changes.
4. Open a pull request with a clear description and screenshots where relevant.

---

## 👩‍💻 Author

**Ashka Singh**

- GitHub: [@sgsinghashka-del](https://github.com/sgsinghashka-del)
- Repository: [Career-AI-Chatbot](https://github.com/sgsinghashka-del/Career-AI-Chatbot)

---

## 📄 License

No license file is currently included in this repository. Add a license before distributing the project or accepting external contributions.

---

<div align="center">

### Build a clearer path to your next opportunity.

⭐ Star the repository if you find it useful.

</div>
