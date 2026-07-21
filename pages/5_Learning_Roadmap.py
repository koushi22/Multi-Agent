import streamlit as st

from agents.learning_agent import build_roadmap, recommend_resources
from database import get_latest_assessment
from utils.helpers import init_session_state, load_css


def main() -> None:
    st.set_page_config(page_title="Learning Roadmap - AI Learning Platform", page_icon="🗺️", layout="wide")
    init_session_state()
    load_css("assets/style.css")

    if not st.session_state.get("authenticated"):
        st.warning("Please log in to access your learning roadmap.")
        return

    user = st.session_state.user
    assessment = get_latest_assessment(user["id"])
    skill_level = assessment["skill_level"] if assessment else "Beginner"
    goal = user.get("learning_goal", "Master new technology")
    roadmap = build_roadmap(skill_level, goal)
    resources = recommend_resources(skill_level)

    st.title("Personalized Learning Roadmap")
    st.write(f"Skill level: **{skill_level}** — Goal: **{goal}**")

    for phase in roadmap["phases"]:
        container = st.container()
        with container:
            st.subheader(f"Phase {phase['phase']}: {phase['title']}")
            st.write(f"**Focus:** {phase['focus']}")
            st.write(f"**Duration:** {phase['duration']}")
            st.write("**Topics:**")
            for topic in phase["topics"]:
                st.write(f"- {topic}")
            st.markdown("---")

    st.markdown("---")
    st.subheader("Recommended resources")
    st.write("### Videos")
    for item in resources["videos"]:
        st.write(f"- {item}")

    st.write("### Courses")
    for item in resources["courses"]:
        st.write(f"- {item}")

    st.write("### Practice")
    for item in resources["practice"]:
        st.write(f"- {item}")

    st.write("### Documentation")
    for item in resources["documentation"]:
        st.write(f"- {item}")


if __name__ == "__main__":
    main()
