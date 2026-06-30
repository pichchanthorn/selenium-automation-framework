"""
03_take_screenshot.py
======================

Demonstrates capturing and saving a timestamped screenshot of a page.

Run with:
    python examples/03_take_screenshot.py
"""

from automation import BrowserManager, get_logger, load_config
from automation.utils import save_screenshot

logger = get_logger(__name__)


def main() -> None:
    config = load_config("config/config.yaml")

    with BrowserManager(config) as browser:
        driver = browser.driver
        driver.get("https://example.com")

        screenshot_path = save_screenshot(
            driver,
            output_dir=config.screenshot_dir,
            name="example_homepage",
        )
        logger.info("Saved screenshot: %s", screenshot_path)


if __name__ == "__main__":
    main()
