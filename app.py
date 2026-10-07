import os
from pathlib import Path

import streamlit as st

from reviewer import analyze_code, render_review_markdown


st.set_page_config(page_title="Code Reviewer AI", page_icon="🔍", layout="wide")


st.title("Code Reviewer AI")
st.caption("Upload or paste any Python, JavaScript, or Java code snippet to review and optimize it.")

with st.sidebar:
    st.header("AI settings")
    st.write("Set the environment variables below to enable OpenAI-powered review:")
    st.code("OPENAI_API_KEY=your_key\nOPENAI_MODEL=gpt-4o-mini")

uploaded_file = st.file_uploader("Upload code file", type=["py", "js", "jsx", "ts", "tsx", "java", "c", "cpp"])
code_input = st.text_area("Paste source code", height=300, placeholder="Paste raw code here...")

if uploaded_file is not None:
    try:
        uploaded_code = uploaded_file.read().decode("utf-8")
        if not code_input.strip():
            code_input = uploaded_code
            st.info(f"Loaded file: {uploaded_file.name}")
    except Exception:
        st.warning("The file could not be read as UTF-8 text. Please paste the source code manually.")

if st.button("Analyze code"):
    source_code = code_input.strip()
    file_name = uploaded_file.name if uploaded_file is not None else "snippet.py"

    if not source_code:
        st.warning("Please upload or paste a code snippet before reviewing.")
    else:
        with st.spinner("Reviewing the code..."):
            review = analyze_code(source_code, file_name)

        st.success("Review complete.")
        st.markdown(render_review_markdown(review), unsafe_allow_html=False)

        with st.expander("Raw structured review data"):
            st.json(review)
