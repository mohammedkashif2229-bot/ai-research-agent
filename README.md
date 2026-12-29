# AI Research Agent

A modular AI research paper summarizer built with **Python**, **Streamlit**, and the **Google Gemini API**. It extracts text from PDF research papers, generates structured 5-point insights, and maintains persistent local memory of past summaries.

---

## Features

- **Modular Architecture:** Clean separation between PDF extraction, LLM summarization, local memory persistence, and user interfaces.
- **Dual Interface:** Includes both a **CLI (v1)** and an interactive **Streamlit Web UI (v2)**.
- **Structured 5-Point Summaries:** Uses `gemini-3.5-flash-lite` to distill dense academic papers into clear, scannable insights.
- **Persistent Local Memory:** Automatically stores and retrieves past paper summaries in a local `history.json` file (ignored by Git for privacy).
- **Secure Credential Handling:** Reads API keys from environment variables via `.env` so credentials are never exposed in source control.

---

## Project Structure

```text
ai-research-agent/
├── src/
│   ├── extractor.py     # PDF text extraction logic (PyPDF)
│   ├── summarizer.py    # Google Gemini API integration & prompt handling
│   └── memory.py        # Local JSON-based persistent history manager
├── main.py              # Command-line interface (v1)
├── app.py               # Streamlit web application (v2)
├── .gitignore           # Excludes .env, history.json, cache, and temp PDFs
└── README.md
