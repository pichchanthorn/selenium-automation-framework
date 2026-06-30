"""
exceptions.py
=============

Custom exception hierarchy for the automation framework.

Using specific exception types (instead of letting raw Selenium
exceptions propagate everywhere) makes calling code easier to read,
easier to test, and easier to handle correctly at the right layer.
"""

from __future__ import annotations


class AutomationError(Exception):
    """Base class for all framework-specific errors."""


class ConfigurationError(AutomationError):
    """Raised when configuration is missing, malformed, or invalid."""


class BrowserInitializationError(AutomationError):
    """Raised when a WebDriver session cannot be created or started."""


class ElementInteractionError(AutomationError):
    """Raised when locating or interacting with a page element fails."""


class NavigationError(AutomationError):
    """Raised when navigating to a URL fails or times out."""
