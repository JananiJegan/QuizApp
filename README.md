# Wiki Quiz App (Gemini-enabled)

This repository contains a Django backend and a React frontend that together implement:

- Tab 1: Generate Quiz — accepts a Wikipedia article URL, scrapes HTML using BeautifulSoup, sends article text to Gemini (via google-generativeai) to generate a quiz, stores data in MySQL, and returns JSON.
- Tab 2: Past Quizzes — lists all processed URLs and shows detailed quiz in a modal.

## Quick setup (developer)

1. Backend (Django)
```bash
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

2. Configure `.env`:
- DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT
- DJANGO_SECRET_KEY
- GEMINI_API_KEY (your Gemini API key from Google AI Studio)

3. Migrate and run:
```bash
python manage.py migrate
python manage.py runserver
```

4. Frontend:
```bash
cd frontend
npm install
npm start
```

Notes:
- This version uses `google-generativeai` to call Gemini directly. Ensure your API key is set in `.env` as `GEMINI_API_KEY`.
- For quick local testing you may switch to sqlite by editing `settings.py`.
