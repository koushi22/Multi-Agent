import streamlit as st
import json

from database import get_progress, save_progress
from utils.charts import build_topic_completion_pie
from utils.helpers import init_session_state, load_css


def main() -> None:
    st.set_page_config(page_title="Progress - AI Learning Platform", page_icon="✅", layout="wide")
    init_session_state()
    load_css("assets/style.css")

    if not st.session_state.get("authenticated"):
        st.warning("Please log in to access progress tracking.")
        return

    user = st.session_state.user
    progress = get_progress(user["id"])
    completed_topics = json.loads(progress["completed_topics"]) if progress and progress["completed_topics"] else []
    progress_percentage = float(progress["progress_percentage"]) if progress else 0.0

    st.title("Progress Tracking")
    st.write("Track your topic completion and update your progress manually.")

    with st.form(key="progress_form"):
        new_topic = st.text_input("Mark a topic complete")
        submit_button = st.form_submit_button("Update Progress")

    if submit_button and new_topic.strip():
        completed_topics.append(new_topic.strip())
        progress_percentage = min(100.0, progress_percentage + 10.0)
        save_progress(
            user_id=user["id"],
            completed_topics=json.dumps(completed_topics),
            progress_percentage=progress_percentage,
            quiz_scores=progress["quiz_scores"] if progress else json.dumps([]),
            streak=(progress["streak"] + 1 if progress else 1),
        )
        st.success("Progress updated successfully.")
        st.write("Your updated progress is shown below.")

    st.metric("Progress Percentage", f"{progress_percentage:.1f}%")
    st.write("### Completed Topics")
    for topic in completed_topics:
        st.write(f"- {topic}")

    chart = build_topic_completion_pie(completed_topics, total_topics=10)
    st.plotly_chart(chart, use_container_width=True)


if __name__ == "__main__":
    main()
