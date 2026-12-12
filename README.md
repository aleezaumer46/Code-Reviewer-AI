# Code Reviewer AI

A Streamlit tool for pasting or uploading source code (`.py`, `.js`, `.jsx`, `.ts`, `.tsx`, `.java`, `.c`, `.cpp`) to get a quick bug report, a plain-English explanation, and a cleaned-up version of the code.

If you provide an OpenAI API key, it runs an LLM-based review; if not, it falls back to a built-in static rule checker so you can still test and use the app offline.

## Screenshots

![Code Reviewer AI Input](images/demo.png)

![Code Reviewer AI Output](images/review-result.png)

## What's inside

- **Local fallback analyzer + optional OpenAI mode:** Flags common risks like division by zero, `eval()`/`exec()`, and unvalidated inputs even without an API key, or uses `gpt-4o-mini` / `gpt-4o` when `OPENAI_API_KEY` is set.
- **1-click sample snippet:** Load a buggy Python example from the sidebar to see a review immediately.
- **Readable output:** Formats the review summary, bug severity list, explanation, and refactored code block cleanly, with a raw JSON view underneath.

## Project layout

- `app.py` — Streamlit web app
- `reviewer.py` — Language detection, static fallback rules, OpenAI integration, and markdown formatting
- `tests/test_reviewer.py` — Unit tests and Streamlit UI (`AppTest`) checks
- `requirements.txt` & `.env.example` — Dependencies and optional environment variables

## Running locally

```bash
git clone https://github.com/aleezaumer46/Code-Reviewer-AI.git
cd Code-Reviewer-AI
python -m venv .venv
.venv\Scripts\activate   # on macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Optionally copy `.env.example` to `.env` and add `OPENAI_API_KEY`, or enter it in the sidebar:

```bash
streamlit run app.py
```

## Tests

```bash
pytest -v
```
