"""Logging setup: INFO+ to a rotating file, WARNING+ to the console."""
import logging
from logging.handlers import RotatingFileHandler

from . import config

_configured = False


def get_logger(name: str = "spendledger") -> logging.Logger:
    global _configured
    root = logging.getLogger("spendledger")
    if not _configured:
        root.setLevel(logging.DEBUG)
        fmt = logging.Formatter("%(asctime)s | %(levelname)-8s | %(name)s | %(message)s")
        try:
            config.LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
            file_handler = RotatingFileHandler(config.LOG_PATH, maxBytes=500_000, backupCount=3, encoding="utf-8")
            file_handler.setLevel(logging.INFO)
            file_handler.setFormatter(fmt)
            root.addHandler(file_handler)
        except OSError:
            pass  # logging must never crash the app
        console = logging.StreamHandler()
        console.setLevel(logging.WARNING)
        console.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))
        root.addHandler(console)
        _configured = True
    return root if name == "spendledger" else root.getChild(name)
