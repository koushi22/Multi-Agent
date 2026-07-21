import streamlit as st

from agents.learning_agent import build_roadmap, create_recommendation_summary, recommend_resources
from database import get_latest_assessment, get_progress
from utils.charts import build_progress_bar
from utils.helpers import init_session_state, load_css


def main() -> None:
    st.set_page_config(page_title="Dashboard - AI Learning Platform", page_icon="📊", layout="wide")
    init_session_state()
    load_css("assets/style.css")

    if not st.session_state.get("authenticated"):
        st.warning("Please log in to access your dashboard.")
        return

    user = st.session_state.user
    st.title(f"Welcome back, {user['name']}!")

    assessment = get_latest_assessment(user["id"])
    progress = get_progress(user["id"])
    skill_level = assessment["skill_level"] if assessment else "Beginner"
    goal = user.get("learning_goal", "Improve technical skills")

    st.markdown("### Quick Snapshot")
    columns = st.columns(4)
    columns[0].metric("Skill Level", skill_level)
    columns[1].metric("Learning Goal", goal)
    columns[2].metric("Latest Score", assessment["score"] if assessment else "N/A")
    columns[3].metric("Progress", f"{progress['progress_percentage']}%" if progress else "0%")

    st.markdown("---")

    st.subheader("Your tailored learning summary")
    summary = create_recommendation_summary(skill_level, goal)
    st.info(summary)

    st.subheader("Roadmap Preview")
    roadmap = build_roadmap(skill_level, goal)
    for phase in roadmap["phases"]:
        with st.expander(f"Phase {phase['phase']}: {phase['title']}"):
            st.write(f"**Focus:** {phase['focus']}")
            st.write(f"**Duration:** {phase['duration']}")
            st.write("**Topics:**")
            st.write("- " + "\n- ".join(phase["topics"]))

    progress_percentage = float(progress["progress_percentage"]) if progress else 0.0
    bar = build_progress_bar(progress_percentage)
    st.plotly_chart(bar, use_container_width=True)

    if progress:
        st.success("Your latest progress is recorded and ready for review.")
    else:
        st.info("Complete your first skill assessment and start tracking progress.")


if __name__ == "__main__":
    main()
