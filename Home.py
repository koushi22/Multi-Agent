import streamlit as st

from database import initialize_db
from utils.helpers import init_session_state, load_css


def main() -> None:
    st.set_page_config(
        page_title="AI-Powered Learning Platform",
        page_icon="📚",
        layout="wide",
    )

    initialize_db()
    init_session_state()
    load_css("assets/style.css")

    st.title("AI-Powered Multi-Agent Personalized Learning Platform")
    st.subheader("Build your custom learning path, track progress, and learn with AI guidance.")

    st.markdown(
        """
        Welcome to the learning platform that personalizes content around your goals, experience level, and learning preferences.
        Use the sidebar or top navigation to register, complete a skill assessment, and access your dashboard.
        """
    )

    st.markdown("---")

    st.write("### Key features")
    st.columns([1, 1, 1])
    col1, col2, col3 = st.columns(3)
    col1.metric("Personalized Roadmap", "Yes")
    col2.metric("Progress Tracking", "Yes")
    col3.metric("AI Mentor", "Yes")

    st.write("### What you can do")
    st.markdown(
        "- Register and log in securely\n"
        "- Complete a skill assessment to evaluate your level\n"
        "- Receive tailored course recommendations and study plans\n"
        "- Track learning progress with charts and metrics\n"
        "- Chat with an AI mentor and save learning history"
    )

    st.markdown("---")

    st.write("### Ready to begin?")
    st.write(
        "Navigate to the Register page to create your account, then go to the Skill Assessment page to unlock your personalized learning roadmap."
    )


if __name__ == "__main__":
    main()
