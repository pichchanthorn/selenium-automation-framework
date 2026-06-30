"""
config_loader.py
=================

Typed configuration loading for the automation framework.

Configuration lives in a simple YAML file (see ``config/config.yaml``)
and is loaded into a frozen ``Config`` dataclass so that the rest of
the codebase gets IDE autocompletion and type checking instead of
passing raw dictionaries around.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from .exceptions import ConfigurationError

_VALID_BROWSERS = {"chrome", "firefox"}


@dataclass(frozen=True, slots=True)
class Config:
    """Typed, immutable representation of the framework configuration."""

    browser: str = "chrome"
    headless: bool = False
    window_width: int = 1280
    window_height: int = 800
    implicit_wait_seconds: int = 5
    explicit_wait_seconds: int = 10
    page_load_timeout_seconds: int = 30
    screenshot_dir: str = "screenshots"
    log_dir: str = "logs"
    log_level: str = "INFO"
    download_dir: str | None = None

    def __post_init__(self) -> None:
        if self.browser.lower() not in _VALID_BROWSERS:
            raise ConfigurationError(
                f"Unsupported browser '{self.browser}'. "
                f"Valid options: {sorted(_VALID_BROWSERS)}"
            )
        if self.window_width <= 0 or self.window_height <= 0:
            raise ConfigurationError("window_width and window_height must be positive.")
        if self.implicit_wait_seconds < 0 or self.explicit_wait_seconds < 0:
            raise ConfigurationError("Wait times must not be negative.")


def load_config(config_path: str | Path = "config/config.yaml") -> Config:
    """
    Load and validate configuration from a YAML file.

    Args:
        config_path: Path to a YAML configuration file. If the file does
            not exist, framework defaults are used instead (so the
            project still runs out of the box).

    Returns:
        A validated, immutable ``Config`` instance.

    Raises:
        ConfigurationError: If the YAML file exists but is malformed,
            or contains invalid values.
    """
    path = Path(config_path)
    if not path.exists():
        return Config()

    try:
        raw_text = path.read_text(encoding="utf-8")
        data: dict[str, Any] = yaml.safe_load(raw_text) or {}
    except yaml.YAMLError as exc:
        raise ConfigurationError(f"Failed to parse config file '{path}': {exc}") from exc

    # Filter out unknown keys rather than failing hard, so the config
    # file can be extended without breaking older framework versions.
    valid_fields = {f for f in Config.__dataclass_fields__}
    filtered = {k: v for k, v in data.items() if k in valid_fields}

    try:
        return Config(**filtered)
    except TypeError as exc:
        raise ConfigurationError(f"Invalid configuration in '{path}': {exc}") from exc
