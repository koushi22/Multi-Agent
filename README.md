# AI-Powered Multi-Agent Personalized Learning Platform

## Project Overview

This project is a portfolio-ready learning platform built with Python and Streamlit. It personalizes study recommendations, learning roadmaps, performance insights, and AI-based mentor support using a multi-agent architecture.

### Key Features

- User registration, login, and secure password hashing
- Skill assessment with automatic scoring and skill-level categorization
- Personalized learning roadmap generation
- Recommended resources including videos, courses, and documentation
- Progress tracking with completion charts and metrics
- Performance analysis with trends, strengths, weaknesses, and tips
- AI mentor chat interface with saved conversation history

## Folder Structure

```
AI-Learning-Platform/
│
├── Home.py
├── requirements.txt
├── README.md
├── .env.example
├── .gitignore
├── database.py
├── auth.py
├── agents/
│   ├── user_profile_agent.py
│   ├── learning_agent.py
│   ├── performance_agent.py
│   └── mentor_agent.py
├── utils/
│   ├── quiz.py
│   ├── charts.py
│   └── helpers.py
├── pages/
│   ├── 1_Login.py
│   ├── 2_Register.py
│   ├── 3_Dashboard.py
│   ├── 4_Skill_Assessment.py
│   ├── 5_Learning_Roadmap.py
│   ├── 6_Resources.py
│   ├── 7_Progress.py
│   ├── 8_Performance.py
│   ├── 9_AI_Mentor.py
│   └── 10_Profile.py
└── assets/
    ├── style.css
    └── images/
```

## Installation

1. Clone the repository.
2. Create a virtual environment: `python -m venv venv`
3. Activate the environment:
   - Windows: `venv\Scripts\activate`
4. Install dependencies: `pip install -r requirements.txt`

## API Setup

1. Copy `.env.example` to `.env`
2. Add your OpenAI API key:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

## Running Locally

Use Streamlit to run the app:

```bash
streamlit run Home.py
```

## Deployment

This app is ready for Streamlit Community Cloud. Ensure `requirements.txt` and `Home.py` are present, then deploy from your GitHub repository.

## Future Enhancements

- Integrate real OpenAI / Gemini calls for the AI Mentor
- Add a true multi-agent orchestration layer for richer personalization
- Expand the dashboard with advanced analytics
- Support user-uploaded learning materials
- Add email verification and password reset flows
