# Selenium Automation Framework

A clean, modern, production-ready framework for **legitimate** browser
automation and testing, built with Python 3.12+ and Selenium 4.

This project demonstrates good architecture and practices for browser
automation: opening pages, reading page content, taking screenshots, and
filling forms on sites you own or are explicitly permitted to test.

> **Scope note:** This framework intentionally contains no functionality
> for bypassing CAPTCHAs, anti-bot/anti-fraud protections, generating
> fake accounts, or defeating identity/student verification systems.
> Only use it against websites you own or have explicit permission to
> automate, and always respect each site's Terms of Service and
> `robots.txt`.

---

## Features

- **Selenium 4 + Selenium Manager** — no manual ChromeDriver/GeckoDriver
  download, no PATH wrangling, no Windows WMIC dependency. Selenium
  automatically resolves the correct driver for your installed browser.
- **Cross-platform** — tested approach works on Windows 11, macOS, and Linux.
- **Object-oriented design** — `BrowserManager` for session lifecycle,
  Page Object Model (`BasePage` / `DemoFormPage`) for page interactions.
- **Typed configuration** — a single `config/config.yaml` file loaded
  into an immutable, validated `Config` dataclass.
- **Structured logging** — console + rotating file logs out of the box.
- **Clear exception hierarchy** — `AutomationError` and friends instead
  of leaking raw Selenium exceptions throughout the codebase.
- **Example scripts** covering the most common automation tasks.
- **Unit tests** for configuration loading (no browser required).

## Project Structure

```
selenium-automation-framework/
├── config/
│   └── config.yaml            # Default runtime configuration
├── examples/
│   ├── 01_open_website.py     # Open a page, read title/URL
│   ├── 02_read_page_content.py# Extract text/links from a page
│   ├── 03_take_screenshot.py  # Capture and save a screenshot
│   └── 04_fill_demo_form.py   # Fill & submit a demo form (POM example)
├── src/
│   └── automation/
│       ├── __init__.py
│       ├── browser_manager.py # WebDriver lifecycle (Chrome/Firefox)
│       ├── config_loader.py   # YAML -> typed Config dataclass
│       ├── exceptions.py      # Custom exception hierarchy
│       ├── logger_setup.py    # Console + rotating file logging
│       ├── pages/
│       │   ├── base_page.py       # POM base class (waits, clicks, etc.)
│       │   └── demo_form_page.py  # Example page object
│       └── utils/
│           └── screenshot.py  # Screenshot helper
├── tests/
│   └── test_config_loader.py
├── logs/                      # Rotating log files (generated)
├── screenshots/               # Saved screenshots (generated)
├── .gitignore
├── LICENSE
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.12 or newer
- Google Chrome and/or Mozilla Firefox installed locally
- Windows 11, macOS, or Linux

## Installation

```powershell
# 1. Clone or download the project, then move into it
cd selenium-automation-framework

# 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Install the project itself in editable mode so `import automation` works
pip install -e .
```

Selenium Manager (bundled with Selenium 4.6+) automatically downloads and
caches the correct WebDriver binary for your installed Chrome/Firefox
version the first time you run an example — no separate driver install
step is required.

## Configuration

Edit `config/config.yaml` to change browser choice, headless mode,
window size, timeouts, and output directories:

```yaml
browser: chrome          # "chrome" or "firefox"
headless: false
window_width: 1280
window_height: 800
implicit_wait_seconds: 5
explicit_wait_seconds: 10
page_load_timeout_seconds: 30
screenshot_dir: screenshots
log_dir: logs
log_level: INFO
download_dir: null
```

If `config/config.yaml` is missing, sensible defaults are used automatically.

## Usage

Run any example script directly:

```powershell
python examples\01_open_website.py
python examples\02_read_page_content.py
python examples\03_take_screenshot.py
python examples\04_fill_demo_form.py
```

Each script:
1. Loads configuration from `config/config.yaml`.
2. Starts a browser session via `BrowserManager` (as a context manager,
   so the browser always closes cleanly, even on error).
3. Performs its automation task.
4. Logs progress to the console and to `logs/automation.log`.

### Minimal example

```python
from automation import BrowserManager, load_config

config = load_config("config/config.yaml")

with BrowserManager(config) as browser:
    driver = browser.driver
    driver.get("https://example.com")
    print(driver.title)
```

### Writing your own page object

```python
from selenium.webdriver.common.by import By
from automation.pages import BasePage

class MyPage(BasePage):
    _SEARCH_BOX = (By.NAME, "q")

    def search(self, query: str) -> None:
        self.type_text(*self._SEARCH_BOX, text=query)
```

## Running Tests

```powershell
pip install -r requirements.txt
pytest
```

Tests cover configuration loading/validation and do not require a browser.

## Extending the Framework

- Add new page objects under `src/automation/pages/`, subclassing `BasePage`.
- Add new reusable helpers under `src/automation/utils/`.
- Add new config fields to the `Config` dataclass in `config_loader.py`
  and to `config/config.yaml`.
- Add new example scripts under `examples/` for new use cases.

## Responsible Use

This framework is provided for legitimate test automation and learning
purposes only:

- Only automate websites you own, or have explicit written permission
  to test.
- Respect each site's Terms of Service, `robots.txt`, and rate limits.
- Do not use this framework to bypass CAPTCHAs, anti-bot protections,
  or identity/account-verification systems, or to create fraudulent
  accounts of any kind.

## License

MIT — see [LICENSE](LICENSE).
