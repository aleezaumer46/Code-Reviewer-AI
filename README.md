# Code Reviewer AI

A lightweight developer utility built to review raw code files, detect likely bugs, explain the logic in plain English, and return cleaner code with markdown-formatted output.

## Features

- Upload raw files such as `.py`, `.js`, `.java`, `.ts`, and `.tsx`
- Paste source code directly into the interface
- Detect probable issues using a fallback static review engine
- Optional OpenAI integration for richer AI-powered reviews
- Render reports using markdown with syntax-highlighted code blocks

## Run locally

1. Create a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy the environment example:
   ```bash
   copy .env.example .env
   ```
4. Start the app:
   ```bash
   streamlit run app.py
   ```

## Environment variables

- `OPENAI_API_KEY`: your OpenAI key
- `OPENAI_MODEL`: optional model name such as `gpt-4o-mini`

If no API key is configured, the app still works in local fallback mode and performs a rule-based review.

## Project goal

This project follows the DecodeLabs brief for an Intelligent Code Reviewer & Explainer: it ingests raw code, applies a structured format, and returns a bug report plus an optimized code block.
