import streamlit as st
from utils.api import summarize_pdf, summarize_youtube

def show_dashboard():
    st.title("🚀 Dashboard")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("📄 PDF Summary")
            pdf = st.file_uploader("Upload PDF", type="pdf")

            if pdf and st.button("Summarize PDF"):
                with st.spinner("Processing..."):
                    result = summarize_pdf(pdf)
                    st.success(result["summary"])

    with col2:
        with st.container(border=True):
            st.subheader("🎥 YouTube Summary")
            url = st.text_input("Enter YouTube URL")

            if url and st.button("Summarize Video"):
                with st.spinner("Processing..."):
                    result = summarize_youtube(url)
                    st.success(result["summary"])