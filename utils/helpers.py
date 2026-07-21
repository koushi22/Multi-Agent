import streamlit as st
from typing import Any, Dict, List


def init_session_state() -> None:
    """Initialize Streamlit session state values used throughout the app."""
    defaults = {
        "authenticated": False,
        "user": None,
        "assessment_submitted": False,
        "user_profile": None,
        "learning_path": None,
        "progress": None,
        "chat_history": [],
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def ensure_authenticated() -> bool:
    """Return True if the current user is authenticated."""
    return bool(st.session_state.get("authenticated", False))


def format_list_for_display(items: List[str]) -> str:
    """Convert a list of items into a display-friendly comma-separated string."""
    if not items:
        return "None yet"
    return ", ".join(items)


def safe_extract(row: Any, key: str, default: Any = None) -> Any:
    """Safely extract a value from a mapping or sqlite row."""
    try:
        return row[key] if row and key in row else default
    except Exception:
        return default


def load_css(file_path: str) -> None:
    """Load custom CSS into Streamlit for styling the app."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            css = f.read()
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.write("Custom style file not found.")
