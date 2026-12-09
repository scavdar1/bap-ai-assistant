# BAP AI Assistant

A question-answering assistant for Boğaziçi University's Scientific Research Projects (BAP) office. It answers questions about BAP rules and procedures using only the official BAP handbook.

## How it works

1. When the server starts, the BAP handbook (`bap_handbook.pdf`) is read and converted to text with **PyPDF2**.
2. A **Flask** web app serves a simple chat page (`templates/`, `static/`).
3. Each question is sent to the **Google Gemini API** (`gemini-2.5-flash`) together with the handbook text as the system instruction, so the model answers only from the document and says so when the information is not there.

## Tech stack

Python · Flask · Google Gemini API (google-genai) · PyPDF2 · HTML/CSS/JavaScript

## Run locally

```bash
pip install flask google-genai PyPDF2
export GEMINI_API_KEY="your-key"
python app.py
```

Then open http://localhost:5000.

## Limitations and next steps

- The whole handbook is passed to the model on every request; a retrieval step (splitting the document into chunks and sending only the relevant ones) would scale better to larger documents.
- No conversation history is kept between questions.

---
Şeyma Çavdar · Boğaziçi University, Computer Education & Instructional Technology
