import os

from dotenv import load_dotenv
import streamlit as st

from reviewer import analyze_code, render_review_markdown


load_dotenv()

st.set_page_config(page_title="Code Reviewer AI", page_icon="🔍", layout="wide")

SAMPLE_SNIPPET = """def divide(a, b):
    return a / b

user_expr = input("Enter expression: ")
print(eval(user_expr))
print(divide(10, 0))
"""

if "code_input" not in st.session_state:
    st.session_state.code_input = ""

st.title("🔍 Code Reviewer AI")
st.caption("Upload or paste Python, JavaScript, TypeScript, Java, or C/C++ code to detect bugs, explain logic, and generate cleaner code.")

with st.sidebar:
    st.header("⚙️ AI Settings")
    sidebar_api_key = st.text_input(
        "OpenAI API Key (Optional)",
        value=os.getenv("OPENAI_API_KEY", ""),
        type="password",
        help="Leave blank to use the built-in static rule-based fallback analyzer.",
    )
    sidebar_model = st.selectbox(
        "Model",
        ["gpt-4o-mini", "gpt-4o", "gpt-4.1-mini"],
        index=0,
    )
    if sidebar_api_key:
        st.success("OpenAI mode enabled")
    else:
        st.info("Running in local static fallback mode (no API key required).")

    st.divider()
    if st.button("📝 Load Sample Buggy Snippet", use_container_width=True):
        st.session_state.code_input = SAMPLE_SNIPPET

uploaded_file = st.file_uploader(
    "Upload code file",
    type=["py", "js", "jsx", "ts", "tsx", "java", "c", "cpp"],
)

if uploaded_file is not None:
    try:
        uploaded_code = uploaded_file.read().decode("utf-8")
        if not st.session_state.code_input.strip():
            st.session_state.code_input = uploaded_code
        st.info(f"Loaded file: {uploaded_file.name}")
    except Exception:
        st.warning("The file could not be read as UTF-8 text. Please paste the source code manually.")

code_input = st.text_area(
    "Paste source code",
    key="code_input",
    height=280,
    placeholder="Paste raw code here or click 'Load Sample Buggy Snippet' in the sidebar...",
)

if st.button("🚀 Analyze Code", type="primary"):
    source_code = code_input.strip()
    file_name = uploaded_file.name if uploaded_file is not None else "snippet.py"

    if not source_code:
        st.warning("Please upload or paste a code snippet before reviewing.")
    else:
        with st.spinner("Reviewing the code..."):
            review = analyze_code(
                source_code,
                file_name,
                api_key=sidebar_api_key.strip() or None,
                model=sidebar_model,
            )

        st.success("Review complete.")
        st.markdown(render_review_markdown(review), unsafe_allow_html=False)

        with st.expander("Raw structured review data"):
            st.json(review)
