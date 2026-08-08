import streamlit as st

from services.persistence.exercise_repository import get_or_create_user


def render_login_wall():
    if st.session_state.get("user_id") is not None:
        return True

    st.title("🏋️ AI Real-time Gym Coach")

    st.markdown(
        "### Welcome! Please enter your name to start your workout session."
    )

    st.caption(
        "Real-time exercise tracking, rep counting, and AI-powered form feedback."
    )

    with st.form("login_form", clear_on_submit=False):
        username = st.text_input(
            "Name",
            placeholder="Enter your name"
        )

        submit_button = st.form_submit_button(
            "Start Session",
            width="stretch"
        )

    if submit_button:
        if not username.strip():
            st.error("Name cannot be empty.")
            return False

        user = get_or_create_user(username.strip())

        st.session_state["user_id"] = user["id"]
        st.session_state["username"] = user["username"]

        st.rerun()

    return False