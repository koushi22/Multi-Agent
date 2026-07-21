import streamlit as st

from database import get_user_by_id
from utils.helpers import init_session_state, load_css


def main() -> None:
    st.set_page_config(page_title="Profile - AI Learning Platform", page_icon="👤")
    init_session_state()
    load_css("assets/style.css")

    if not st.session_state.get("authenticated"):
        st.warning("Please log in to access your profile.")
        return

    user = get_user_by_id(st.session_state.user["id"])

    st.title("Profile")
    st.write("View your account details and learning goal.")

    if not user:
        st.error("Unable to load profile information.")
        return

    st.write(f"**Name:** {user['name']}")
    st.write(f"**Email:** {user['email']}")
    st.write(f"**Learning Goal:** {user['learning_goal']}")
    st.write(f"**Account Created:** {user['created_at']}")

    st.markdown("---")
    st.write("Use your profile to manage your goals and return to the dashboard anytime.")


if __name__ == "__main__":
    main()
