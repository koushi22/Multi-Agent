import streamlit as st

from agents.mentor_agent import (
    generate_quiz_question,
    summarize_conversation_history,
    get_mentor_tips,
    get_openai_mentor_response,
    is_openai_configured,
)
from database import add_chat_message, get_chat_history
from utils.helpers import init_session_state, load_css


def main() -> None:
    st.set_page_config(page_title="AI Mentor - AI Learning Platform", page_icon="🤖", layout="wide")
    init_session_state()
    load_css("assets/style.css")

    if not st.session_state.get("authenticated"):
        st.warning("Please log in to chat with the AI mentor.")
        return

    user = st.session_state.user
    st.title("AI Study Mentor")
    st.write("Ask questions, get explanations, and receive study advice from your AI mentor.")

    chat_history = get_chat_history(user["id"])
    summarized_history = summarize_conversation_history([
        {"role": row["role"], "message": row["message"]} for row in chat_history
    ])
    st.write("### Conversation Summary")
    st.write(summarized_history)

    with st.form(key="mentor_form"):
        user_input = st.text_input("Ask a question or request advice.")
        question_type = st.selectbox("Question Type", ["General", "Interview", "Quiz", "Concept"])
        submit_button = st.form_submit_button("Send")

    if submit_button and user_input.strip():
        response_data = get_openai_mentor_response(
            user_name=user["name"],
            question=user_input.strip(),
            chat_history=[{"role": row["role"], "message": row["message"]} for row in chat_history],
            skill_level="Beginner",
            question_type=question_type,
        )

        add_chat_message(user["id"], "user", user_input.strip())
        st.write(f"**You:** {user_input.strip()}")

        if response_data["success"]:
            if response_data.get("fallback"):
                st.warning(response_data.get("note", "Using local fallback mode."))
            else:
                st.success("AI mentor responded successfully.")

            add_chat_message(user["id"], "assistant", response_data["content"])
            st.write(response_data["content"])
            chat_history.append({"role": "user", "message": user_input.strip()})
            chat_history.append({"role": "assistant", "message": response_data["content"]})
        else:
            st.error(response_data["content"])
            st.info("Try a simpler question or use the local practice quiz while your OpenAI quota is fixed.")

    if st.button("Generate Practice Quiz"):
        quiz = generate_quiz_question("Python Basics")
        st.write("### Practice Quiz")
        st.write(f"**Question:** {quiz['question']}")
        st.write(f"**Answer:** {quiz['answer']}")

    st.write("### Saved Conversation")
    for row in chat_history:
        role = row["role"].capitalize()
        st.write(f"**{role}:** {row['message']}")

    st.write("### Mentor Tips")
    for tip in get_mentor_tips("Beginner", question_type if question_type else "General"):
        st.write(f"- {tip}")


if __name__ == "__main__":
    main()
