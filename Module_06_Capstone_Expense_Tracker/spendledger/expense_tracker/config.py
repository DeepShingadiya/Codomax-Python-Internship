"""Central configuration. Paths can be overridden with environment variables."""
import os
from pathlib import Path

BASE_DIR = Path(os.environ.get("SPENDLEDGER_HOME", Path.home() / ".spendledger"))
DB_PATH = Path(os.environ.get("SPENDLEDGER_DB", BASE_DIR / "expenses.db"))
LOG_PATH = Path(os.environ.get("SPENDLEDGER_LOG", BASE_DIR / "spendledger.log"))

CURRENCY_SYMBOL = "₹"
DEFAULT_CATEGORIES = ("Food", "Travel", "Rent", "Bills", "Shopping", "Health", "Education", "Other")
DATE_FORMAT = "%Y-%m-%d"
