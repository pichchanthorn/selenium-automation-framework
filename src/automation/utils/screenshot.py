"""
screenshot.py
=============

Helper for saving timestamped screenshots from an active WebDriver
session.
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

from selenium.common.exceptions import WebDriverException
from selenium.webdriver.remote.webdriver import WebDriver

from ..exceptions import AutomationError
from ..logger_setup import get_logger

logger = get_logger(__name__)


def save_screenshot(
    driver: WebDriver,
    output_dir: str | Path = "screenshots",
    name: str = "screenshot",
) -> Path:
    """
    Capture and save a screenshot of the current browser viewport.

    Args:
        driver: An active Selenium WebDriver instance.
        output_dir: Directory the screenshot will be written to
            (created automatically if it does not exist).
        name: Base filename (a timestamp is appended automatically).

    Returns:
        The path to the saved screenshot file.

    Raises:
        AutomationError: If the screenshot could not be captured.
    """
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = out_path / f"{name}_{timestamp}.png"

    try:
        success = driver.save_screenshot(str(file_path))
    except WebDriverException as exc:
        raise AutomationError(f"Failed to capture screenshot: {exc}") from exc

    if not success:
        raise AutomationError("Driver reported screenshot capture failure.")

    logger.info("Screenshot saved to %s", file_path)
    return file_path
