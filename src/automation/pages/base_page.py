"""
base_page.py
============

Base class for the Page Object Model (POM). Concrete page classes
(e.g. ``DemoFormPage``) subclass ``BasePage`` and expose
domain-specific methods built on top of these primitives.

Centralizing waits and error handling here keeps individual page
classes short and keeps Selenium-specific exception handling out of
example/business scripts.
"""

from __future__ import annotations

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from ..exceptions import ElementInteractionError, NavigationError
from ..logger_setup import get_logger

logger = get_logger(__name__)


class BasePage:
    """Common functionality shared by all page objects."""

    def __init__(self, driver: WebDriver, explicit_wait_seconds: int = 10) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, explicit_wait_seconds)

    def open(self, url: str) -> None:
        """Navigate to ``url``, raising ``NavigationError`` on failure."""
        logger.info("Navigating to %s", url)
        try:
            self.driver.get(url)
        except TimeoutException as exc:
            raise NavigationError(f"Timed out loading '{url}': {exc}") from exc

    def find(self, by: By, locator: str) -> WebElement:
        """Wait for and return a single element, raising on timeout."""
        try:
            return self.wait.until(EC.presence_of_element_located((by, locator)))
        except TimeoutException as exc:
            raise ElementInteractionError(
                f"Element not found within timeout: ({by}, '{locator}')"
            ) from exc

    def click(self, by: By, locator: str) -> None:
        """Wait until an element is clickable, then click it."""
        try:
            element = self.wait.until(EC.element_to_be_clickable((by, locator)))
            element.click()
            logger.debug("Clicked element (%s, '%s')", by, locator)
        except TimeoutException as exc:
            raise ElementInteractionError(
                f"Element not clickable within timeout: ({by}, '{locator}')"
            ) from exc

    def type_text(self, by: By, locator: str, text: str, clear_first: bool = True) -> None:
        """Locate an input element and type text into it."""
        element = self.find(by, locator)
        if clear_first:
            element.clear()
        element.send_keys(text)
        logger.debug("Typed text into element (%s, '%s')", by, locator)

    def get_text(self, by: By, locator: str) -> str:
        """Return the visible text of an element."""
        return self.find(by, locator).text

    def get_title(self) -> str:
        """Return the current page title."""
        return self.driver.title

    def get_page_source_length(self) -> int:
        """Return the length (in characters) of the current page source."""
        return len(self.driver.page_source)
