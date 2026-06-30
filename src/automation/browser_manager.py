"""
browser_manager.py
===================

Lifecycle management for Selenium WebDriver sessions.

Key design points:

- Uses **Selenium Manager** (built into Selenium >= 4.6) so no manual
  ChromeDriver/GeckoDriver download or PATH configuration is required.
  Selenium automatically resolves and caches the correct driver binary
  for the locally installed browser version.
- Works on Windows 11, macOS, and Linux without OS-specific driver
  logic (no WMIC, no manual registry/version probing).
- Exposes a context-manager interface so driver cleanup is guaranteed
  even if an exception occurs mid-automation.
- Centralizes Chrome/Firefox option configuration in one place.
"""

from __future__ import annotations

from pathlib import Path
from types import TracebackType
from typing import Self

from selenium import webdriver
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.remote.webdriver import WebDriver

from .config_loader import Config
from .exceptions import BrowserInitializationError
from .logger_setup import get_logger

logger = get_logger(__name__)


class BrowserManager:
    """
    Creates and manages the lifecycle of a Selenium WebDriver session.

    Example:
        >>> with BrowserManager(config) as browser:
        ...     driver = browser.driver
        ...     driver.get("https://example.com")
    """

    def __init__(self, config: Config) -> None:
        self._config = config
        self._driver: WebDriver | None = None

    @property
    def driver(self) -> WebDriver:
        """Return the active WebDriver instance, starting one if needed."""
        if self._driver is None:
            self._driver = self._create_driver()
        return self._driver

    def __enter__(self) -> Self:
        # Eagerly start the browser so failures surface immediately.
        self._driver = self._create_driver()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.quit()

    def quit(self) -> None:
        """Gracefully close the browser and release resources."""
        if self._driver is not None:
            try:
                self._driver.quit()
                logger.info("Browser session closed.")
            except WebDriverException as exc:
                logger.warning("Error while closing browser session: %s", exc)
            finally:
                self._driver = None

    # -- internal helpers ---------------------------------------------------

    def _create_driver(self) -> WebDriver:
        browser_name = self._config.browser.lower()
        logger.info("Starting %s WebDriver session (headless=%s)...",
                    browser_name, self._config.headless)
        try:
            if browser_name == "chrome":
                driver = webdriver.Chrome(options=self._build_chrome_options())
            elif browser_name == "firefox":
                driver = webdriver.Firefox(options=self._build_firefox_options())
            else:
                # Already validated in Config, but guarded here defensively.
                raise BrowserInitializationError(
                    f"Unsupported browser: {self._config.browser}"
                )
        except WebDriverException as exc:
            raise BrowserInitializationError(
                f"Failed to start {browser_name} WebDriver session. "
                f"Ensure {browser_name.capitalize()} is installed. "
                f"Original error: {exc}"
            ) from exc

        driver.set_window_size(self._config.window_width, self._config.window_height)
        driver.implicitly_wait(self._config.implicit_wait_seconds)
        driver.set_page_load_timeout(self._config.page_load_timeout_seconds)

        logger.info("WebDriver session started successfully.")
        return driver

    def _build_chrome_options(self) -> ChromeOptions:
        options = ChromeOptions()
        if self._config.headless:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument(
            f"--window-size={self._config.window_width},{self._config.window_height}"
        )

        if self._config.download_dir:
            download_dir = str(Path(self._config.download_dir).resolve())
            Path(download_dir).mkdir(parents=True, exist_ok=True)
            options.add_experimental_option(
                "prefs",
                {
                    "download.default_directory": download_dir,
                    "download.prompt_for_download": False,
                },
            )

        # NOTE: No Service(executable_path=...) is configured here.
        # Selenium Manager (bundled with Selenium >= 4.6) automatically
        # locates or downloads a matching driver for the installed
        # browser version. This removes the need for manual driver
        # management entirely.
        return options

    def _build_firefox_options(self) -> FirefoxOptions:
        options = FirefoxOptions()
        if self._config.headless:
            options.add_argument("-headless")
        options.set_preference(
            "browser.download.folderList", 2 if self._config.download_dir else 1
        )
        if self._config.download_dir:
            download_dir = str(Path(self._config.download_dir).resolve())
            Path(download_dir).mkdir(parents=True, exist_ok=True)
            options.set_preference("browser.download.dir", download_dir)
            options.set_preference(
                "browser.helperApps.neverAsk.saveToDisk", "application/octet-stream"
            )
        return options
