import os

from dotenv import load_dotenv
import streamlit as st

from reviewer import analyze_code, render_review_markdown


SUPPORTED_EXTENSIONS = ["py", "js", "jsx", "ts", "tsx", "java", "c", "cpp"]
OPENAI_MODELS = ["gpt-4o-mini", "gpt-4o", "gpt-4.1-mini"]


def main() -> None:
    load_dotenv()

    st.set_page_config(page_title="Code Reviewer AI", page_icon="🔍", layout="wide")
    st.title("🔍 Code Reviewer AI")
    st.caption(
        "Upload or paste Python, JavaScript, TypeScript, Java, or C/C++ code "
        "to detect bugs, explain logic, and generate cleaner code."
    )

    with st.sidebar:
        st.header("⚙️ AI Settings")
        sidebar_api_key = st.text_input(
            "OpenAI API Key (Optional)",
            value=os.getenv("OPENAI_API_KEY", ""),
            type="password",
            help="Leave blank to use the built-in static rule-based analyzer.",
        )
        sidebar_model = st.selectbox("Model", OPENAI_MODELS, index=0)
        if sidebar_api_key.strip():
            st.success("OpenAI mode enabled.")
        else:
            st.info("Running in local static mode (no API key required).")

    uploaded_file = st.file_uploader("Upload code file", type=SUPPORTED_EXTENSIONS)
    code_input = st.text_area(
        "Paste source code",
        height=280,
        placeholder="Paste your source code here...",
    )

    if uploaded_file is not None:
        try:
            uploaded_code = uploaded_file.read().decode("utf-8")
            if not code_input.strip():
                code_input = uploaded_code
            st.info(f"Loaded file: {uploaded_file.name}")
        except UnicodeDecodeError:
            st.warning("Could not decode file as UTF-8 text. Please paste the source code manually.")

    if not st.button("Analyze Code", type="primary"):
        return

    source_code = code_input.strip()
    file_name = uploaded_file.name if uploaded_file is not None else "snippet.py"

    if not source_code:
        st.warning("Please upload or paste a code snippet before reviewing.")
        return

    with st.spinner("Reviewing code..."):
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


if __name__ == "__main__":
    main()
