import streamlit as st
import json

from agents.performance_agent import compute_progress_trends, identify_strengths_and_weaknesses, generate_weekly_report, create_improvement_tips
from database import get_latest_assessment, get_progress
from utils.helpers import init_session_state, load_css
from utils.charts import build_quiz_score_chart


def main() -> None:
    st.set_page_config(page_title="Performance - AI Learning Platform", page_icon="📈", layout="wide")
    init_session_state()
    load_css("assets/style.css")

    if not st.session_state.get("authenticated"):
        st.warning("Please log in to access performance analytics.")
        return

    user = st.session_state.user
    assessment = get_latest_assessment(user["id"])
    progress = get_progress(user["id"])
    skill_level = assessment["skill_level"] if assessment else "Beginner"
    quiz_scores = json.loads(progress["quiz_scores"]) if progress and progress["quiz_scores"] else []
    completed_topics = json.loads(progress["completed_topics"]) if progress and progress["completed_topics"] else []
    weak_topics = ["Algorithms", "Debugging"] if skill_level != "Advanced" else ["System Design"]

    st.title("Performance Dashboard")
    st.write("Review your quiz history, strengths, weaknesses, and weekly progress report.")

    trend_data = compute_progress_trends(quiz_scores, progress["streak"] if progress else 0)
    st.metric("Trend", trend_data["trend"])
    st.metric("Average Score", trend_data.get("average_score", "N/A"))
    st.metric("Last Score", trend_data.get("last_score", "N/A"))
    st.metric("Streak", trend_data.get("streak", "0 days"))

    st.write("### Weekly Report")
    st.info(generate_weekly_report(skill_level, quiz_scores, completed_topics, weak_topics))

    strengths_and_weaknesses = identify_strengths_and_weaknesses(completed_topics, weak_topics)
    st.write("### Strengths")
    for item in strengths_and_weaknesses["strengths"]:
        st.write(f"- {item}")
    st.write("### Weaknesses")
    for item in strengths_and_weaknesses["weaknesses"]:
        st.write(f"- {item}")

    st.write("### Improvement Tips")
    for tip in create_improvement_tips(skill_level, weak_topics):
        st.write(f"- {tip}")

    chart = build_quiz_score_chart(quiz_scores)
    st.plotly_chart(chart, use_container_width=True)


if __name__ == "__main__":
    main()
