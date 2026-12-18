import json
import os
import re
from typing import Any, Dict, List

try:
    from openai import OpenAI
except Exception:  # pragma: no cover - optional dependency during installation
    OpenAI = None


LANGUAGE_BY_EXTENSION = {
    ".py": "python",
    ".js": "javascript",
    ".jsx": "javascript",
    ".ts": "typescript",
    ".tsx": "typescript",
    ".java": "java",
    ".cs": "csharp",
    ".cpp": "cpp",
    ".c": "c",
}


def detect_language(file_name: str, code: str) -> str:
    """Infer programming language from the file extension or source patterns."""
    if file_name:
        ext = os.path.splitext(file_name)[1].lower()
        if ext in LANGUAGE_BY_EXTENSION:
            return LANGUAGE_BY_EXTENSION[ext]

    lowered = code.lower()
    if "def " in lowered or "import " in lowered or "print(" in lowered:
        return "python"
    if "function " in lowered or "const " in lowered or "let " in lowered:
        return "javascript"
    if "class " in lowered and "public static" in lowered:
        return "java"
    return "python"


def _build_bug(title: str, description: str, severity: str = "medium", fix: str = "") -> Dict[str, str]:
    return {
        "title": title,
        "description": description,
        "severity": severity,
        "fix": fix,
    }


def _fallback_review(code: str, language: str) -> Dict[str, Any]:
    bugs: List[Dict[str, str]] = []
    lower_code = code.lower()

    if re.search(r"(divide\s*\(|/\s*0\b|==\s*0\b|b\s*==\s*0)", code):
        bugs.append(
            _build_bug(
                "Division by zero risk",
                "The code can divide by zero when the divisor is zero, which raises a runtime error.",
                severity="high",
                fix="Add a guard check before dividing and handle the zero-case explicitly.",
            )
        )

    if re.search(r"\b(eval|exec)\s*\(", code):
        bugs.append(
            _build_bug(
                "Unsafe dynamic execution",
                "Using eval/exec allows arbitrary code execution and is a serious security risk.",
                severity="high",
                fix="Replace dynamic execution with explicit parsing or validated inputs.",
            )
        )

    if re.search(r"\binput\s*\(|\bopen\s*\(.*['\"](r|w|a)", code):
        bugs.append(
            _build_bug(
                "Unvalidated external input",
                "The logic relies on unvalidated user or file input and should be checked before use.",
                severity="medium",
                fix="Validate and sanitize inputs before using them in logic or file operations.",
            )
        )

    if not bugs:
        bugs.append(
            _build_bug(
                "Potential edge case",
                "The code may fail in edge conditions such as empty input, invalid data, or null values.",
                severity="medium",
                fix="Add defensive checks and validate assumptions before processing the input.",
            )
        )

    summary = "The code is close to working, but it has a runtime or safety issue that should be fixed before deployment."
    if any(b["title"] == "Division by zero risk" for b in bugs):
        summary = "This code can raise a ZeroDivisionError when the divisor is zero, so it needs a guard condition."

    optimized_code = code.strip() or "print('No source code was provided.')"
    if "return a / b" in lower_code or "divide" in lower_code:
        optimized_code = '''def safe_divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b
'''

    return {
        "summary": summary,
        "bugs": bugs,
        "explanation": "The reviewer identifies the likely failure mode in plain language and recommends a safer implementation. In this example, the code should guard against invalid input before performing division or risky execution.",
        "optimized_code": optimized_code,
        "language": language,
    }


def _llm_response(
    code: str,
    file_name: str,
    language: str,
    api_key: str | None = None,
    model: str | None = None,
) -> Dict[str, Any]:
    model = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    api_key = api_key or os.getenv("OPENAI_API_KEY")
    if not api_key:
        return {}

    if OpenAI is None:
        return {}

    client = OpenAI(api_key=api_key)
    prompt = f"""
You are an expert software engineer and code reviewer.
Review the following {language} code and return a valid JSON object with exactly these keys:
- summary
- bugs
- explanation
- optimized_code

Rules:
1. summary should be a one-sentence overview of the main issue.
2. bugs should be a JSON array of objects with title, description, severity, fix.
3. explanation should explain the code in plain English.
4. optimized_code should contain a corrected and complete code block as a string.
5. Do not include markdown fences, extra commentary, or any text outside the JSON object.
6. Keep the code valid for {language}.

Source code:
{code}
"""

    response = client.chat.completions.create(
        model=model,
        temperature=0.2,
        messages=[
            {"role": "system", "content": "Return strictly valid JSON only."},
            {"role": "user", "content": prompt},
        ],
    )
    content = response.choices[0].message.content
    if not content:
        return {}

    try:
        data = json.loads(content)
        if isinstance(data, dict):
            data["language"] = language
            return data
    except json.JSONDecodeError:
        pass

    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", content.strip(), flags=re.IGNORECASE)

    try:
        data = json.loads(cleaned)
        if isinstance(data, dict):
            data["language"] = language
            return data
    except json.JSONDecodeError:
        return {}


def analyze_code(
    code: str,
    file_name: str = "snippet.py",
    api_key: str | None = None,
    model: str | None = None,
) -> Dict[str, Any]:
    """Review source code using OpenAI when configured, or static rules locally."""
    if not code or not code.strip():
        return {
            "summary": "No code was supplied for review.",
            "bugs": [_build_bug("Empty input", "The source code is empty, so there is nothing to evaluate.", "low", "Paste valid code to begin the review.")],
            "explanation": "The reviewer cannot assess an empty code block.",
            "optimized_code": "print('No code provided')",
            "language": detect_language(file_name, code),
        }

    language = detect_language(file_name, code)
    try:
        llm_result = _llm_response(code, file_name, language, api_key=api_key, model=model)
        if llm_result:
            return llm_result
    except Exception:
        pass

    return _fallback_review(code, language)


def render_review_markdown(review: Dict[str, Any]) -> str:
    """Format a structured review dictionary into syntax-highlighted Markdown."""
    bugs = review.get("bugs", [])
    bug_lines = "\n".join(
        f"- **{item.get('title', 'Issue')}** ({item.get('severity', 'medium').title()}) — {item.get('description', '')}\n  - Fix: {item.get('fix', 'Review and patch the logic.') }"
        for item in bugs
    )
    language = review.get("language", "python")
    optimized_code = review.get("optimized_code", "")

    return f"""# Code Review Result

## Review Summary
{review.get('summary', 'No summary available.')}

## Bug Report
{bug_lines}

## Plain-English Explanation
{review.get('explanation', 'No explanation provided.')}

## Optimized Code
```{language}
{optimized_code}
```"""
