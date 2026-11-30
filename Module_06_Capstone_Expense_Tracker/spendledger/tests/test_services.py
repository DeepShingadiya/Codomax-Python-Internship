import unittest

from expense_tracker.database import Database
from expense_tracker.exceptions import ExpenseNotFoundError, ValidationError
from expense_tracker.services import ExpenseService


class ExpenseServiceTests(unittest.TestCase):
    def setUp(self):
        self.svc = ExpenseService(Database(":memory:"))

    def test_add_and_list(self):
        e = self.svc.add("249.50", "food", "lunch", "2026-12-05")
        self.assertEqual(e.amount_paise, 24950)
        self.assertEqual(e.category, "Food")
        self.assertEqual(len(self.svc.list_expenses()), 1)

    def test_invalid_amounts_rejected(self):
        for bad in ("abc", "-5", "0", "10.999", "NaN"):
            with self.assertRaises(ValidationError):
                self.svc.add(bad, "food")

    def test_invalid_date_rejected(self):
        with self.assertRaises(ValidationError):
            self.svc.add("10", "food", spent_on="05/12/2026")

    def test_delete_missing_raises(self):
        with self.assertRaises(ExpenseNotFoundError):
            self.svc.delete(999)

    def test_monthly_summary_and_budget(self):
        self.svc.add("300", "food", spent_on="2026-12-01")
        self.svc.add("200", "food", spent_on="2026-12-09")
        self.svc.add("999", "travel", spent_on="2026-11-30")
        self.assertEqual(self.svc.monthly_summary(2026, 12), [("Food", 50000)])
        self.svc.set_budget("food", "400")
        status = self.svc.budget_report(2026, 12)[0]
        self.assertTrue(status.over_budget)
        self.assertEqual(status.percent_used, 125.0)

    def test_bad_month(self):
        with self.assertRaises(ValidationError):
            self.svc.monthly_summary(2026, 13)


if __name__ == "__main__":
    unittest.main()
