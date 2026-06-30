"""
01_open_website.py
===================

The simplest possible example: start a browser, open a public
website, read its title, and shut the browser down cleanly.

Run with:
    python examples/01_open_website.py
"""

from automation import BrowserManager, get_logger, load_config

logger = get_logger(__name__)


def main() -> None:
    config = load_config("config/config.yaml")

    with BrowserManager(config) as browser:
        driver = browser.driver
        driver.get("https://example.com")
        logger.info("Page title: %s", driver.title)
        logger.info("Current URL: %s", driver.current_url)


if __name__ == "__main__":
    main()
