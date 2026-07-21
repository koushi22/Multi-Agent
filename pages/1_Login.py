import streamlit as st

from auth import authenticate_user
from utils.helpers import init_session_state, load_css


def main() -> None:
    st.set_page_config(page_title="Login - AI Learning Platform", page_icon="🔐")
    init_session_state()
    load_css("assets/style.css")

    st.title("Login")
    st.write("Enter your credentials to access your personalized learning dashboard.")

    if st.session_state.get("authenticated"):
        st.success(f"You are already logged in as {st.session_state.user['email']}.")
        st.write("Use the sidebar to navigate to the Dashboard or other pages.")
        return

    with st.form(key="login_form"):
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        submit_button = st.form_submit_button("Log In")

    if submit_button:
        user = authenticate_user(email.strip(), password)
        if user:
            st.session_state.authenticated = True
            st.session_state.user = user
            st.success("Login successful.")
            st.write("You can now navigate to the Dashboard or other pages.")
            return
        else:
            st.error("Login failed. Check your email and password.")


if __name__ == "__main__":
    main()
