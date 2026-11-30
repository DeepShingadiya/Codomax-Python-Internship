# Module 05 — FastAPI REST API

CRUD API backed by SQLite with SQLAlchemy, Pydantic validation, HTTP Basic authentication, and interactive OpenAPI documentation.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```
Visit `http://127.0.0.1:8000/docs`.

## Demo authentication
Username: `admin`  
Password: `change-me`

## Endpoints
- `GET /` — status
- `GET /items` — list items (authenticated)
- `GET /items/{id}` — read item (authenticated)
- `POST /items` — create item (authenticated)
- `PUT /items/{id}` — update item (authenticated)
- `DELETE /items/{id}` — delete item (authenticated)

Example JSON:
```json
{"name":"Notebook","description":"Demo product","price":120.0}
```
> Demo-only credentials and HTTP Basic are not production security. Do not deploy with these credentials or use real private data. Use HTTPS, password hashing, robust token/session management and secrets management for a production application.
