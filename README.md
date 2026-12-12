# 🔍 Code Reviewer AI

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-Optional-412991?style=flat-square&logo=openai&logoColor=white)
![Pytest](https://img.shields.io/badge/Tests-5_Passed-22C55E?style=flat-square&logo=pytest&logoColor=white)

An intelligent developer utility built with **Python** and **Streamlit** to inspect raw source code, detect bugs and security risks, explain logic in plain English, and output cleaner, refactored code. Works both with **OpenAI LLMs** and in **zero-key local static fallback mode**.

---

## 📸 Screenshots

### Code Input & Review Trigger
![Code Reviewer AI Interface](images/demo.png)

### Bug Report, Plain-English Explanation & Optimized Code
![Code Reviewer AI Output](images/review-result.png)

---

## ✨ Features

- **Multi-Language Support:** Upload or paste `.py`, `.js`, `.jsx`, `.ts`, `.tsx`, `.java`, `.c`, and `.cpp` files.
- **Dual Analysis Modes:**
  - **Local Static Fallback Engine:** Detects division-by-zero risks, unsafe `eval()`/`exec()`, unvalidated input/file operations, and edge cases offline without an API key.
  - **OpenAI Integration:** Optional `OPENAI_API_KEY` (via `.env` or sidebar) for deep AI-powered reviews using `gpt-4o-mini`, `gpt-4o`, or `gpt-4.1-mini`.
- **1-Click Sample Snippet:** Load a buggy Python snippet from the sidebar to test immediately.
- **Structured Markdown & JSON Output:** Displays Review Summary, Bug Report with severity & fixes, Plain-English Explanation, and syntax-highlighted Optimized Code.

---

## 📂 Project Structure

```text
Code-Reviewer-AI/
├── app.py                   # Streamlit web interface
├── reviewer.py              # Language detection, static fallback & LLM review engine
├── tests/
│   └── test_reviewer.py     # Automated pytest unit suite
├── images/
│   ├── demo.png             # App interface screenshot
│   └── review-result.png    # Bug report & optimized code screenshot
├── documentation/
│   └── Generative AI project 4.pdf
├── pytest.ini               # Pytest root & testpath configuration
├── requirements.txt         # Project dependencies
├── .env.example             # Sample environment variables
└── README.md                # Documentation
```

---

## ⚙️ Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/aleezaumer46/Code-Reviewer-AI.git
   cd Code-Reviewer-AI
   ```

2. **Create and activate a virtual environment:**
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Optional — configure OpenAI API key:**
   ```bash
   copy .env.example .env
   ```
   *(If omitted, the app runs automatically in local static fallback mode, or you can enter a key in the sidebar.)*

5. **Start the application:**
   ```bash
   streamlit run app.py
   ```

---

## 🧪 Running Tests

```bash
pytest -v
```

---

## 👩‍💻 Author

**Aleeza Umer** — BSAI Student | AI & Machine Learning Enthusiast  
GitHub: [@aleezaumer46](https://github.com/aleezaumer46)
