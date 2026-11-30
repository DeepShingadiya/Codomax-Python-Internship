"""Business logic: validates input, talks to the database, builds reports."""
import csv
from calendar import monthrange
from dataclasses import dataclass
from datetime import date
from pathlib import Path

from .database import Database
from .exceptions import ValidationError
from .logger import get_logger
from .models import Expense, clean_category, parse_amount, parse_date

log = get_logger("services")


@dataclass(frozen=True)
class BudgetStatus:
    category: str
    limit_paise: int
    spent_paise: int

    @property
    def remaining_paise(self) -> int:
        return self.limit_paise - self.spent_paise

    @property
    def percent_used(self) -> float:
        return round(self.spent_paise / self.limit_paise * 100, 1)

    @property
    def over_budget(self) -> bool:
        return self.spent_paise > self.limit_paise


def month_bounds(year: int, month: int) -> tuple[date, date]:
    if not 1 <= month <= 12:
        raise ValidationError("Month must be between 1 and 12.")
    return date(year, month, 1), date(year, month, monthrange(year, month)[1])


class ExpenseService:
    def __init__(self, db: Database):
        self.db = db

    def add(self, amount, category, note="", spent_on=None) -> Expense:
        return self.db.add_expense(parse_amount(amount), clean_category(category),
                                   (note or "").strip(), parse_date(spent_on))

    def delete(self, expense_id: int) -> None:
        self.db.delete_expense(expense_id)

    def list_expenses(self, category=None, month=None, year=None, limit=None) -> list[Expense]:
        start = end = None
        if month:
            start, end = month_bounds(year or date.today().year, month)
        return self.db.list_expenses(clean_category(category) if category else None, start, end, limit)

    def monthly_summary(self, year: int, month: int) -> list[tuple[str, int]]:
        start, end = month_bounds(year, month)
        return self.db.totals_by_category(start, end)

    def set_budget(self, category: str, amount) -> None:
        self.db.set_budget(clean_category(category), parse_amount(amount))

    def budget_report(self, year: int, month: int) -> list[BudgetStatus]:
        spent = dict(self.monthly_summary(year, month))
        return [BudgetStatus(cat, limit, spent.get(cat, 0))
                for cat, limit in sorted(self.db.get_budgets().items())]

    def export_csv(self, path: str) -> int:
        expenses = self.db.list_expenses()
        try:
            with open(Path(path), "w", newline="", encoding="utf-8") as fh:
                writer = csv.writer(fh)
                writer.writerow(["id", "date", "category", "amount", "note"])
                for e in expenses:
                    writer.writerow([e.id, e.spent_on.isoformat(), e.category, f"{e.amount:.2f}", e.note])
        except OSError as exc:
            log.error("CSV export failed: %s", exc)
            raise ValidationError(f"Could not write '{path}': {exc.strerror}") from exc
        log.info("Exported %d expenses to %s", len(expenses), path)
        return len(expenses)
