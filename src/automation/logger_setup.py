"""
logger_setup.py
================

Centralized logging configuration for the automation framework.

Every module obtains its logger via :func:`get_logger`, which lazily
configures a root "automation" logger the first time it is called.
Logs are written both to the console and to a rotating log file so
that long automation runs do not produce unbounded log files.
"""

from __future__ import annotations

import logging
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path

_CONFIGURED = False
_LOGGER_NAME = "automation"


def _configure_root_logger(log_dir: str | Path, level: str) -> None:
    """Configure the root 'automation' logger exactly once."""
    global _CONFIGURED
    if _CONFIGURED:
        return

    log_path = Path(log_dir)
    log_path.mkdir(parents=True, exist_ok=True)

    root_logger = logging.getLogger(_LOGGER_NAME)
    root_logger.setLevel(level.upper())
    root_logger.propagate = False

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    console_handler = logging.StreamHandler(stream=sys.stdout)
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)

    file_handler = RotatingFileHandler(
        filename=log_path / "automation.log",
        maxBytes=2 * 1024 * 1024,  # 2 MB per file
        backupCount=5,
        encoding="utf-8",
    )
    file_handler.setFormatter(formatter)
    root_logger.addHandler(file_handler)

    _CONFIGURED = True


def get_logger(
    name: str,
    log_dir: str | Path = "logs",
    level: str = "INFO",
) -> logging.Logger:
    """
    Return a module-level logger configured under the 'automation' namespace.

    Args:
        name: Typically ``__name__`` of the calling module.
        log_dir: Directory where rotating log files are written.
        level: Logging level for the root automation logger
               (e.g. "DEBUG", "INFO", "WARNING").

    Returns:
        A configured ``logging.Logger`` instance.
    """
    _configure_root_logger(log_dir, level)
    return logging.getLogger(f"{_LOGGER_NAME}.{name}")
