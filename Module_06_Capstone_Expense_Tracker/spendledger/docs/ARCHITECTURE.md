# Architecture notes

See the "System architecture" section of the main README. Request flow for `add 250 food`:

1. `cli.py` parses arguments and calls `ExpenseService.add`.
2. `services.py` runs `parse_amount`, `clean_category` and `parse_date` from `models.py`. Any failure raises `ValidationError`.
3. `database.py` inserts the row inside a transaction and logs the new id.
4. `cli.py` prints the confirmation. If an `ExpenseTrackerError` was raised, it logs a warning, prints the message and exits with code 1.
