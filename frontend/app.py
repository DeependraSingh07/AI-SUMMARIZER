import sys
import os

sys.path.append(os.path.dirname(__file__))
import streamlit as st

# Import your modules safely
import pages.dashboard as dashboard
import pages.history as history
from styles.theme import apply_theme

# Page config
st.set_page_config(
    page_title="AI Summarizer",
    page_icon="🧠",
    layout="wide"
)

# Apply custom theme
apply_theme()

# Initialize session
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------------- LOGIN PAGE ----------------
if not st.session_state.logged_in:
    st.markdown(
        "<h1 style='text-align: center;'>🧠 AI Summarizer</h1>",
        unsafe_allow_html=True
    )
    st.markdown(
        "<p style='text-align: center;'>Summarize PDFs & YouTube videos using AI</p>",
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login", use_container_width=True):
            if username == "admin" and password == "admin":
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Invalid credentials")

    # Stop execution so dashboard doesn't load
    st.stop()

# ---------------- SIDEBAR ----------------
st.sidebar.title("📂 Navigation")

page = st.sidebar.radio(
    "Go to",
    ["Dashboard", "History"]
)

# ---------------- PAGE ROUTING ----------------
if page == "Dashboard":
    dashboard.show_dashboard()

elif page == "History":
    history.show_history()