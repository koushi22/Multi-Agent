import streamlit as st

from agents.learning_agent import recommend_resources
from database import get_latest_assessment
from utils.helpers import init_session_state, load_css


def main() -> None:
    st.set_page_config(page_title="Resources - AI Learning Platform", page_icon="📚")
    init_session_state()
    load_css("assets/style.css")

    if not st.session_state.get("authenticated"):
        st.warning("Please log in to view recommended resources.")
        return

    user = st.session_state.user
    assessment = get_latest_assessment(user["id"])
    skill_level = assessment["skill_level"] if assessment else "Beginner"
    resources = recommend_resources(skill_level)

    st.title("Learning Resources")
    st.write("Curated resources to support your personalized roadmap.")

    st.subheader("Video Tutorials")
    for item in resources["videos"]:
        st.write(f"- {item}")

    st.subheader("Courses")
    for item in resources["courses"]:
        st.write(f"- {item}")

    st.subheader("Practice Platforms")
    for item in resources["practice"]:
        st.write(f"- {item}")

    st.subheader("Official Documentation")
    for item in resources["documentation"]:
        st.write(f"- {item}")


if __name__ == "__main__":
    main()
