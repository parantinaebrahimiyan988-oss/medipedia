# MediPedia – Medical Knowledge Hub

An interactive English-language medical learning website built with Python Flask, SQLite, HTML, CSS, and JavaScript.

## Features
- 12 educational disease and condition summaries with search
- 8 human anatomy system pages
- 10 medicine profiles with general safety notes
- 15-question interactive medical quiz with score and explanations
- Bookmark feature backed by SQLite
- About and demo Contact pages
- Responsive layout for desktop and mobile

## Run on Windows
1. Install Python 3.10 or newer.
2. Extract the project ZIP.
3. Double-click `run_windows.bat`.
4. Wait until Flask shows `Running on http://127.0.0.1:5000`.
5. Open that address in Edge or Chrome.
6. Keep the black terminal window open while using the site.

## Run manually
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## Deployment
This project includes a `Procfile` and `render.yaml` as a starting point for a Python-capable hosting provider. Push the project to a Git repository and create a web service using:
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`

A host-provided public subdomain may be available. A custom domain is separate and may require registration and payment. Confirm the instructor's exact domain requirement.

## Important notes
- This is a student educational demo, not a clinical reference or diagnostic tool.
- The Contact form is a demonstration and does not send email or store submitted personal information.
- The SQLite database is local. Some hosting platforms use temporary storage unless persistent storage is configured.
- `run_windows.bat` is a launcher script, not a compiled standalone `.exe`. If the instructor specifically requires an `.exe`, package and test it separately (for example with PyInstaller).
