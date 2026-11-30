# Module 05 Learning Notes

- **FastAPI:** Python framework for building APIs.
- **Route/endpoint:** URL and function that handles a request.
- **HTTP methods:** GET reads; POST creates; PUT updates; DELETE removes.
- **SQLite:** file-based relational database.
- **SQLAlchemy:** ORM maps Python objects to database rows.
- **Pydantic:** validates incoming data against schemas.
- **Authentication:** API endpoints require demo HTTP Basic credentials in this sample.
- **Testing:** `/docs` allows interactive testing; `test_api.py` contains starter tests.

## Manual testing checklist
- [ ] Root endpoint responds.
- [ ] Try GET `/items` without credentials (expect 401).
- [ ] Create item using POST.
- [ ] List items using GET.
- [ ] Fetch item by ID.
- [ ] Update item using PUT.
- [ ] Delete item using DELETE.
- [ ] Try invalid price and verify validation rejects it.
- [ ] Try unknown item ID and verify 404.
