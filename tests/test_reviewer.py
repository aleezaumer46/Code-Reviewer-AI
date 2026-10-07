from reviewer import analyze_code, render_review_markdown


def test_analyze_code_returns_bug_report_for_python_snippet():
    code = '''
    def divide(a, b):
        return a / b

    result = divide(10, 0)
    print(result)
    '''

    review = analyze_code(code, "sample.py")

    assert review["language"] == "python"
    assert len(review["bugs"]) >= 1
    assert "divide" in review["optimized_code"] or "ZeroDivisionError" in review["summary"]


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
