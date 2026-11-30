"""SQLite access layer. All SQL lives here."""
import sqlite3
from contextlib import contextmanager
from datetime import date
from pathlib import Path
from typing import Iterator

from . import config
from .exceptions import DatabaseError, ExpenseNotFoundError
from .logger import get_logger
from .models import Expense

log = get_logger("database")

SCHEMA = """
CREATE TABLE IF NOT EXISTS expenses (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    amount_paise INTEGER NOT NULL CHECK (amount_paise > 0),
    category     TEXT    NOT NULL,
    note         TEXT    NOT NULL DEFAULT '',
    spent_on     TEXT    NOT NULL,
    created_at   TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX IF NOT EXISTS idx_expenses_date ON expenses(spent_on);
CREATE INDEX IF NOT EXISTS idx_expenses_category ON expenses(category);

CREATE TABLE IF NOT EXISTS budgets (
    category      TEXT PRIMARY KEY,
    monthly_paise INTEGER NOT NULL CHECK (monthly_paise > 0)
);
"""


class Database:
    def __init__(self, path=None):
        self.path = str(path or config.DB_PATH)
        self._keep = None
        if self.path == ":memory:":  # keep one connection alive (used by tests)
            self._keep = sqlite3.connect(":memory:")
        else:
            Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        conn = self._keep or sqlite3.connect(self.path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except sqlite3.Error as exc:
            conn.rollback()
            log.error("Database error: %s", exc)
            raise DatabaseError(str(exc)) from exc
        finally:
            if conn is not self._keep:
                conn.close()

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.executescript(SCHEMA)
        log.debug("Schema ready at %s", self.path)

    @staticmethod
    def _row(row: sqlite3.Row) -> Expense:
        return Expense(row["id"], row["amount_paise"], row["category"], row["note"],
                       date.fromisoformat(row["spent_on"]))

    def add_expense(self, amount_paise: int, category: str, note: str, spent_on: date) -> Expense:
        with self._connect() as conn:
            cur = conn.execute(
                "INSERT INTO expenses (amount_paise, category, note, spent_on) VALUES (?, ?, ?, ?)",
                (amount_paise, category, note, spent_on.isoformat()))
            row = conn.execute("SELECT * FROM expenses WHERE id = ?", (cur.lastrowid,)).fetchone()
        log.info("Added expense id=%s amount_paise=%s category=%s", row["id"], amount_paise, category)
        return self._row(row)

    def delete_expense(self, expense_id: int) -> None:
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
            if cur.rowcount == 0:
                raise ExpenseNotFoundError(f"No expense with id {expense_id}.")
        log.info("Deleted expense id=%s", expense_id)

    def list_expenses(self, category=None, start=None, end=None, limit=None) -> list[Expense]:
        sql, params = "SELECT * FROM expenses WHERE 1=1", []
        if category:
            sql += " AND category = ?"; params.append(category)
        if start:
            sql += " AND spent_on >= ?"; params.append(start.isoformat())
        if end:
            sql += " AND spent_on <= ?"; params.append(end.isoformat())
        sql += " ORDER BY spent_on DESC, id DESC"
        if limit:
            sql += " LIMIT ?"; params.append(limit)
        with self._connect() as conn:
            return [self._row(r) for r in conn.execute(sql, params).fetchall()]

    def totals_by_category(self, start: date, end: date) -> list[tuple[str, int]]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT category, SUM(amount_paise) AS total FROM expenses "
                "WHERE spent_on BETWEEN ? AND ? GROUP BY category ORDER BY total DESC",
                (start.isoformat(), end.isoformat())).fetchall()
        return [(r["category"], r["total"]) for r in rows]

    def set_budget(self, category: str, monthly_paise: int) -> None:
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO budgets (category, monthly_paise) VALUES (?, ?) "
                "ON CONFLICT(category) DO UPDATE SET monthly_paise = excluded.monthly_paise",
                (category, monthly_paise))
        log.info("Budget set category=%s monthly_paise=%s", category, monthly_paise)

    def get_budgets(self) -> dict[str, int]:
        with self._connect() as conn:
            return {r["category"]: r["monthly_paise"] for r in conn.execute("SELECT * FROM budgets")}
