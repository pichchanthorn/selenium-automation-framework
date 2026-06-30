"""
02_read_page_content.py
========================

Demonstrates reading content from a page: extracting the page title,
all visible link texts, and the length of the page source. Uses
Selenium's own public "Web form" practice page as the target.

Run with:
    python examples/02_read_page_content.py
"""

from selenium.webdriver.common.by import By

from automation import BrowserManager, get_logger, load_config
from automation.pages import BasePage

logger = get_logger(__name__)

TARGET_URL = "https://www.selenium.dev/selenium/web/web-form.html"


def main() -> None:
    config = load_config("config/config.yaml")

    with BrowserManager(config) as browser:
        page = BasePage(browser.driver, config.explicit_wait_seconds)
        page.open(TARGET_URL)

        logger.info("Title: %s", page.get_title())
        logger.info("Page source length: %d characters", page.get_page_source_length())

        links = browser.driver.find_elements(By.TAG_NAME, "a")
        logger.info("Found %d link(s) on the page:", len(links))
        for link in links:
            text = link.text.strip()
            if text:
                logger.info("  - %s", text)


if __name__ == "__main__":
    main()
