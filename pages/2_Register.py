import streamlit as st

from auth import register_user
from utils.helpers import init_session_state, load_css


def main() -> None:
    st.set_page_config(page_title="Register - AI Learning Platform", page_icon="📝")
    init_session_state()
    load_css("assets/style.css")

    st.title("Register")
    st.write("Create an account to start your personalized learning journey.")

    with st.form(key="register_form"):
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        learning_goal = st.text_area("Learning Goal", help="Describe what you want to learn or achieve.")
        submit_button = st.form_submit_button("Create Account")

    if submit_button:
        if not name or not email or not password:
            st.error("Please fill in all required fields.")
            return

        user_id = register_user(name.strip(), email.strip(), password, learning_goal.strip())
        if user_id:
            st.success("Account created successfully. Please log in to continue.")
            st.info("Go to the Login page from the sidebar.")
        else:
            st.error("A user with this email already exists.")


if __name__ == "__main__":
    main()
