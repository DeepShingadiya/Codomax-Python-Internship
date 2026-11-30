"""Plain data models and input validation."""
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal, InvalidOperation

from . import config
from .exceptions import ValidationError


@dataclass(frozen=True)
class Expense:
    id: int
    amount_paise: int
    category: str
    note: str
    spent_on: date

    @property
    def amount(self) -> Decimal:
        return Decimal(self.amount_paise) / 100


def parse_amount(raw) -> int:
    """Convert user input like '249.50' to integer paise (avoids float errors)."""
    try:
        value = Decimal(str(raw).strip())
    except InvalidOperation:
        raise ValidationError(f"'{raw}' is not a valid amount.")
    if not value.is_finite():
        raise ValidationError(f"'{raw}' is not a valid amount.")
    if value <= 0:
        raise ValidationError("Amount must be greater than zero.")
    if value != value.quantize(Decimal("0.01")):
        raise ValidationError("Amount can have at most 2 decimal places.")
    return int(value * 100)


def parse_date(raw) -> date:
    if not raw:
        return date.today()
    try:
        return datetime.strptime(raw, config.DATE_FORMAT).date()
    except ValueError:
        raise ValidationError(f"'{raw}' is not a valid date. Use YYYY-MM-DD.")


def clean_category(raw: str) -> str:
    name = (raw or "").strip().title()
    if not name:
        raise ValidationError("Category cannot be empty.")
    if len(name) > 30:
        raise ValidationError("Category must be 30 characters or fewer.")
    return name


def format_money(paise: int) -> str:
    return f"{config.CURRENCY_SYMBOL}{paise / 100:,.2f}"
