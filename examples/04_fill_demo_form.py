"""
04_fill_demo_form.py
=====================

Demonstrates the Page Object Model by filling out and submitting
Selenium's official public practice form, then reading back the
confirmation message.

Run with:
    python examples/04_fill_demo_form.py
"""

from automation import BrowserManager, get_logger, load_config
from automation.pages import DemoFormPage

logger = get_logger(__name__)


def main() -> None:
    config = load_config("config/config.yaml")

    with BrowserManager(config) as browser:
        form = DemoFormPage(browser.driver, config.explicit_wait_seconds)
        form.load()

        form.fill_text_field("Hello from the automation framework!")
        form.fill_textarea("This is a demo run against Selenium's own practice page.")
        form.select_dropdown_option("Two")
        form.submit()

        logger.info("Result message: %s", form.get_result_message())


if __name__ == "__main__":
    main()
