"""Command-line interface (argparse). Contains no business logic."""
import argparse
import sys
from datetime import date

from . import __version__
from .database import Database
from .exceptions import ExpenseTrackerError
from .logger import get_logger
from .models import format_money
from .services import ExpenseService

log = get_logger("cli")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="spendledger", description="Track your spending from the terminal.")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command", required=True)

    a = sub.add_parser("add", help="record an expense")
    a.add_argument("amount"); a.add_argument("category")
    a.add_argument("-n", "--note", default=""); a.add_argument("-d", "--date", help="YYYY-MM-DD (default today)")

    l = sub.add_parser("list", help="show expenses")
    l.add_argument("-c", "--category"); l.add_argument("-m", "--month", type=int)
    l.add_argument("-y", "--year", type=int); l.add_argument("--limit", type=int, default=20)

    d = sub.add_parser("delete", help="delete an expense by id"); d.add_argument("id", type=int)

    s = sub.add_parser("summary", help="totals by category for a month")
    s.add_argument("-m", "--month", type=int, default=date.today().month)
    s.add_argument("-y", "--year", type=int, default=date.today().year)

    b = sub.add_parser("budget", help="set or check monthly budgets")
    bs = b.add_subparsers(dest="budget_cmd", required=True)
    bset = bs.add_parser("set"); bset.add_argument("category"); bset.add_argument("amount")
    bchk = bs.add_parser("check")
    bchk.add_argument("-m", "--month", type=int, default=date.today().month)
    bchk.add_argument("-y", "--year", type=int, default=date.today().year)

    e = sub.add_parser("export", help="export all expenses to CSV"); e.add_argument("path")
    return p


def _print_table(rows, headers):
    widths = [max(len(str(x)) for x in col) for col in zip(headers, *rows)]
    line = lambda r: "  ".join(str(c).ljust(w) for c, w in zip(r, widths))
    print(line(headers)); print("  ".join("-" * w for w in widths))
    for r in rows:
        print(line(r))


def run(args: argparse.Namespace, service: ExpenseService) -> None:
    if args.command == "add":
        e = service.add(args.amount, args.category, args.note, args.date)
        print(f"Added #{e.id}: {format_money(e.amount_paise)} on {e.category} ({e.spent_on})")
    elif args.command == "list":
        items = service.list_expenses(args.category, args.month, args.year, args.limit)
        if not items:
            print("No expenses found. Add one with: spendledger add 250 food -n lunch"); return
        _print_table([(e.id, e.spent_on, e.category, format_money(e.amount_paise), e.note) for e in items],
                     ["ID", "Date", "Category", "Amount", "Note"])
    elif args.command == "delete":
        service.delete(args.id); print(f"Deleted expense #{args.id}")
    elif args.command == "summary":
        totals = service.monthly_summary(args.year, args.month)
        if not totals:
            print("No spending recorded for that month."); return
        _print_table([(c, format_money(t)) for c, t in totals], ["Category", "Total"])
        print(f"\nMonth total: {format_money(sum(t for _, t in totals))}")
    elif args.command == "budget":
        if args.budget_cmd == "set":
            service.set_budget(args.category, args.amount); print("Budget saved.")
        else:
            report = service.budget_report(args.year, args.month)
            if not report:
                print("No budgets set. Try: spendledger budget set food 5000"); return
            _print_table([(r.category, format_money(r.limit_paise), format_money(r.spent_paise),
                           f"{r.percent_used}%", "OVER" if r.over_budget else "ok") for r in report],
                         ["Category", "Budget", "Spent", "Used", "Status"])
    elif args.command == "export":
        print(f"Exported {service.export_csv(args.path)} expenses to {args.path}")


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        run(args, ExpenseService(Database()))
        return 0
    except ExpenseTrackerError as exc:      # expected, user-facing problems
        log.warning("%s", exc)
        return 1
    except KeyboardInterrupt:
        print("\nCancelled."); return 130
    except Exception:                        # unexpected: log traceback, show short message
        log.exception("Unexpected failure")
        print("Something went wrong. Details are in the log file.", file=sys.stderr)
        return 2
