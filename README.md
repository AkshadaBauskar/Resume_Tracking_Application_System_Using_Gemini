# Modified Resume Tracking (ATS) — Gemini Flash + Streamlit
A fast, reliable Applicant Tracking helper that scores a resume against a pasted Job Description (JD), highlights missing keywords, and returns a concise profile summary—all in a single-page Streamlit app.
This build is text-only (no PDF→image conversion), making it portable and easy to run on Windows/Mac/Linux.

### Features
Paste JD + upload resume (PDF) → click Submit
Direct text extraction from PDF (no Poppler/vision dependency)
Single JSON response with:
1. "JD Match" — a percentage string (e.g., "78%")
2. "MissingKeywords" — array of absent skills/terms
3. "Profile Summary" — short, recruiter-friendly blurb
Graceful fallback: if JSON parsing fails, the raw model text is shown

### How it works (High Level)
User input in Streamlit: text area for JD + PDF resume uploader
PDF → Text using PyPDF2.PdfReader.extract_text()
Prompt build: fill an ATS template with {text} (resume) and {jd}
LLM call: GenerativeModel("gemini-2.5-flash") → generate_content(prompt)

### Tech Stack
Python 3.10+
Streamlit for the web UI
PyPDF2 for text extraction
google-generativeai for Gemini 2.5 Flash
python-dotenv for loading GOOGLE_API_KEY 

### Setup
1) Create & activate a virtual environment
```
python -m venv venv
```
2) Install dependencies
```
pip install -r requirements.txt
```
3) Run
```
streamlit run app.py
```
