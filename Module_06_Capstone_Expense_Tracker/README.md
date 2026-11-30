# Module 06 — Capstone: Expense Tracker

Portfolio-ready Flask application with SQLite storage, form validation, spending totals, category summaries, expense history, and delete operation.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`.

## Features
- Add expenses with name, category, amount, date and optional note
- Validate inputs and reject invalid amounts
- Total spending dashboard
- Category-based summaries
- Expense history sorted by date
- Delete expense entries
- SQLite persistence
- Responsive layout

## Architecture
Browser → Flask routes → SQLAlchemy ORM → SQLite database  
HTML templates render data returned by Flask.

## Demo video checklist
1. Start the app and show the home page.
2. Add 2–3 expenses across categories.
3. Show total and category summaries.
4. Show history and delete one entry.
5. Stop the app and explain how to install and run.

## Deployment
For a real deployment, use a hosting provider that supports Python web apps, configure environment variables, set a secure secret, disable debug mode, and use a production server such as Gunicorn. Confirm persistent storage and HTTPS. This starter app is local-first; deployment requires provider-specific setup.
