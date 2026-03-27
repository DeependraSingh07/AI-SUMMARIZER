import streamlit as st

def apply_theme():
    st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #020617, #020617);
    }
    button {
        border-radius: 10px !important;
    }
    </style>
    """, unsafe_allow_html=True)