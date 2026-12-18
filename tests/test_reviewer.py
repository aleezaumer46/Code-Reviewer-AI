from streamlit.testing.v1 import AppTest

from reviewer import analyze_code, detect_language, render_review_markdown


def test_analyze_code_returns_bug_report_for_python_snippet():
    code = """
def divide(a, b):
    return a / b

result = divide(10, 0)
print(result)
"""
    review = analyze_code(code, "sample.py", api_key=None)

    assert review["language"] == "python"
    assert len(review["bugs"]) >= 1
    assert "divide" in review["optimized_code"] or "ZeroDivisionError" in review["summary"]


def test_analyze_code_detects_unsafe_eval_and_input():
    code = "x = input('val: ')\nprint(eval(x))"
    review = analyze_code(code, "unsafe.py", api_key=None)

    titles = [bug["title"] for bug in review["bugs"]]
    assert "Unsafe dynamic execution" in titles
    assert "Unvalidated external input" in titles


def test_analyze_code_handles_empty_input():
    review = analyze_code("   ", "empty.py", api_key=None)

    assert review["bugs"][0]["title"] == "Empty input"
    assert review["language"] == "python"


def test_detect_language_by_extension_and_content():
    assert detect_language("app.ts", "") == "typescript"
    assert detect_language("Main.java", "") == "java"
    assert detect_language("", "const x = 42;") == "javascript"


def test_render_review_markdown_contains_sections():
    review = {
        "summary": "The code is valid but has edge-case issues.",
        "bugs": [{"title": "Division by zero", "description": "The function can divide by zero."}],
        "explanation": "This function should guard the divisor.",
        "optimized_code": "def safe_divide(a, b):\n    if b == 0:\n        return None\n    return a / b\n",
        "language": "python",
    }
    markdown = render_review_markdown(review)

    assert "## Review Summary" in markdown
    assert "## Bug Report" in markdown
    assert "```python" in markdown


def test_streamlit_ui_analyzes_user_code(monkeypatch):
    monkeypatch.setattr("dotenv.load_dotenv", lambda *args, **kwargs: False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)

    at = AppTest.from_file("app.py").run(timeout=15)
    assert not at.exception

    at.text_area[0].input("def divide(a, b):\n    return a / b\n").run(timeout=15)
    analyze_btn = next(b for b in at.button if "Analyze Code" in b.label)
    analyze_btn.click().run(timeout=15)
    assert not at.exception
    assert any("Review complete" in s.value for s in at.success)
