# SpendLedger

A command-line expense tracker written in Python. It records spending in SQLite, reports monthly totals by category, checks spending against budgets and logs everything it does.

**Python Capstone Project, Module 06** · Built by Deep (MCA, LJ University) · Internship with Codomax Digital Solutions

- Live website and demo: `https://YOUR-SITE.netlify.app`
- Demo video: `PASTE-YOUR-VIDEO-LINK-HERE`

## Features

- Add, list and delete expenses
- Monthly summary by category
- Monthly budgets per category with a used-percentage and OVER flag
- CSV export
- Input validation with clear messages (bad amount, bad date, unknown id)
- Rotating log file for every action and every error
- Standard library only, no packages to install

## Requirements

Python 3.10 or newer.

## Setup

```bash
git clone https://github.com/YOUR-USERNAME/spendledger.git
cd spendledger
python main.py --help
```

## Usage

```bash
python main.py add 250 food -n "lunch at canteen"
python main.py add 1200 travel -d 2026-12-02
python main.py list
python main.py list -c food -m 12 -y 2026
python main.py summary -m 12 -y 2026
python main.py budget set food 3000
python main.py budget check -m 12 -y 2026
python main.py export expenses.csv
python main.py delete 1
```

Amounts are in rupees with at most two decimals. Dates use `YYYY-MM-DD` and default to today.

## Project structure

```
spendledger/
├── main.py                  # entry point
├── expense_tracker/
│   ├── cli.py               # argument parsing and output only
│   ├── services.py          # business rules, budgets, CSV export
│   ├── database.py          # all SQL, transactions, rollback
│   ├── models.py            # Expense dataclass, validation helpers
│   ├── exceptions.py        # custom exception hierarchy
│   ├── logger.py            # logging configuration
│   └── config.py            # paths and constants
├── tests/test_services.py   # unit tests (in-memory SQLite)
├── site/index.html          # portfolio website with live demo
└── docs/ARCHITECTURE.md
```

## System architecture

```
CLI  ->  ExpenseService  ->  Database (SQLite)
 |            |                   |
 |            +---- models / exceptions / logger ----+
 +---- converts ExpenseTrackerError to exit code 1
```

Design decisions:

- **Layers**: the CLI never runs SQL and the database layer never prints, so each part can be tested alone.
- **Money as integers**: amounts are stored in paise (₹249.50 becomes 24950) to avoid floating-point rounding errors.
- **Exception safety**: every expected failure is an `ExpenseTrackerError` subclass. The CLI catches those and exits with code 1. Anything unexpected is logged with a traceback and exits with code 2. Database writes roll back on error.
- **Logging**: INFO and above go to a rotating file (`~/.spendledger/spendledger.log`). WARNING and above also appear in the terminal.

## Database schema

```sql
CREATE TABLE expenses (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    amount_paise INTEGER NOT NULL CHECK (amount_paise > 0),
    category     TEXT    NOT NULL,
    note         TEXT    NOT NULL DEFAULT '',
    spent_on     TEXT    NOT NULL,          -- ISO date
    created_at   TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_expenses_date     ON expenses(spent_on);
CREATE INDEX idx_expenses_category ON expenses(category);

CREATE TABLE budgets (
    category      TEXT PRIMARY KEY,
    monthly_paise INTEGER NOT NULL CHECK (monthly_paise > 0)
);
```

## Configuration

| Variable | Default | Purpose |
|---|---|---|
| `SPENDLEDGER_HOME` | `~/.spendledger` | Folder for data and logs |
| `SPENDLEDGER_DB` | `$SPENDLEDGER_HOME/expenses.db` | Database file |
| `SPENDLEDGER_LOG` | `$SPENDLEDGER_HOME/spendledger.log` | Log file |

## Running the tests

```bash
python -m unittest discover -s tests -t . -v
```

## Deploying the website

The `site/` folder is a static page. On Netlify: **Add new site > Deploy manually**, then drag the `site` folder in. Or connect the GitHub repo and set the publish directory to `site`.

## Licence

MIT
