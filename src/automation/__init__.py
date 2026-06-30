"""
automation
==========

A clean, production-ready Selenium 4 browser-automation framework.

This package provides:

- ``BrowserManager``  : lifecycle management for WebDriver instances
                        (Chrome / Firefox) using Selenium Manager.
- ``Config`` / ``load_config`` : typed configuration loading from YAML.
- ``pages``           : Page Object Model base classes and example pages.
- ``utils``           : small helpers (screenshots, etc.).
- ``exceptions``      : framework-specific exception hierarchy.
- ``logger_setup``    : centralized logging configuration.

The framework is intended strictly for legitimate, authorized browser
automation and testing (sites you own or have explicit permission to
automate). It contains no functionality for bypassing CAPTCHAs,
anti-bot protections, or identity/account-verification systems.
"""

from .browser_manager import BrowserManager
from .config_loader import Config, load_config
from .exceptions import (
    AutomationError,
    BrowserInitializationError,
    ConfigurationError,
    ElementInteractionError,
)
from .logger_setup import get_logger

__all__ = [
    "BrowserManager",
    "Config",
    "load_config",
    "AutomationError",
    "BrowserInitializationError",
    "ConfigurationError",
    "ElementInteractionError",
    "get_logger",
]

__version__ = "1.0.0"
