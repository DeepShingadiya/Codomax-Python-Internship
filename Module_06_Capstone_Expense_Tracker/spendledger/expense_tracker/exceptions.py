"""Custom exceptions so callers can handle failures precisely."""


class ExpenseTrackerError(Exception):
    """Base class for every error raised by this application."""


class ValidationError(ExpenseTrackerError):
    """User input is missing or malformed."""


class ExpenseNotFoundError(ExpenseTrackerError):
    """No expense exists with the requested id."""


class DatabaseError(ExpenseTrackerError):
    """The database could not be read or written."""
