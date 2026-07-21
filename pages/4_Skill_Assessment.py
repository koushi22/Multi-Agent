import streamlit as st
import json

from database import save_assessment
from utils.helpers import init_session_state, load_css
from utils.quiz import get_assessment_questions, score_assessment, categorize_skill_level


def main() -> None:
    st.set_page_config(page_title="Skill Assessment - AI Learning Platform", page_icon="🧠")
    init_session_state()
    load_css("assets/style.css")

    if not st.session_state.get("authenticated"):
        st.warning("Please log in to complete the skill assessment.")
        return

    st.title("Skill Assessment")
    st.write("Answer the questions to discover your skill level and personalized study roadmap.")

    questions = get_assessment_questions()
    answers = {}

    with st.form(key="assessment_form"):
        for idx, item in enumerate(questions):
            answers[idx] = st.radio(item["question"], item["options"], key=f"question_{idx}")

        submit_button = st.form_submit_button("Submit Assessment")

    if submit_button:
        score, correct_count = score_assessment(answers)
        skill_level = categorize_skill_level(score)
        save_assessment(
            user_id=st.session_state.user["id"],
            answers=json.dumps(answers),
            score=score,
            skill_level=skill_level,
        )
        st.success(f"Assessment complete! You scored {score}% and have been categorized as {skill_level}.")
        st.balloons()
        st.info("Visit Dashboard to view your personalized roadmap and progress tools.")


if __name__ == "__main__":
    main()
