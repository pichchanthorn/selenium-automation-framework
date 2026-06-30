"""
demo_form_page.py
==================

Page object for Selenium's own official demo/practice form:

    https://www.selenium.dev/selenium/web/web-form.html

This page is published and maintained by the Selenium project
specifically for testing and learning purposes, which makes it a
safe, legitimate target for demonstrating form-filling automation
without touching any third-party production service.
"""

from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

from .base_page import BasePage

DEMO_FORM_URL = "https://www.selenium.dev/selenium/web/web-form.html"


class DemoFormPage(BasePage):
    """Page object for the public Selenium 'Web form' practice page."""

    # -- locators -------------------------------------------------------
    _TEXT_INPUT = (By.NAME, "my-text")
    _TEXTAREA = (By.NAME, "my-textarea")
    _DROPDOWN = (By.NAME, "my-select")
    _SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    _RESULT_MESSAGE = (By.ID, "message")

    def __init__(self, driver: WebDriver, explicit_wait_seconds: int = 10) -> None:
        super().__init__(driver, explicit_wait_seconds)

    def load(self) -> None:
        """Navigate to the demo form page."""
        self.open(DEMO_FORM_URL)

    def fill_text_field(self, value: str) -> None:
        """Fill the single-line text input field."""
        self.type_text(*self._TEXT_INPUT, text=value)

    def fill_textarea(self, value: str) -> None:
        """Fill the multi-line textarea field."""
        self.type_text(*self._TEXTAREA, text=value)

    def select_dropdown_option(self, visible_text: str) -> None:
        """Select an option from the dropdown by its visible text."""
        from selenium.webdriver.support.ui import Select

        dropdown_element = self.find(*self._DROPDOWN)
        Select(dropdown_element).select_by_visible_text(visible_text)

    def submit(self) -> None:
        """Submit the form."""
        self.click(*self._SUBMIT_BUTTON)

    def get_result_message(self) -> str:
        """Return the confirmation message shown after submission."""
        return self.get_text(*self._RESULT_MESSAGE)
