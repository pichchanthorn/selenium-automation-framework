"""
test_config_loader.py
======================

Unit tests for configuration loading and validation. These tests do
not launch a browser, so they run quickly and in any CI environment.
"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from automation.config_loader import Config, load_config  # noqa: E402
from automation.exceptions import ConfigurationError  # noqa: E402


def test_default_config_is_valid() -> None:
    config = Config()
    assert config.browser == "chrome"
    assert config.window_width > 0
    assert config.window_height > 0


def test_invalid_browser_raises() -> None:
    with pytest.raises(ConfigurationError):
        Config(browser="internet-explorer")


def test_negative_window_size_raises() -> None:
    with pytest.raises(ConfigurationError):
        Config(window_width=-100)


def test_load_config_missing_file_returns_defaults(tmp_path: Path) -> None:
    missing_path = tmp_path / "does_not_exist.yaml"
    config = load_config(missing_path)
    assert config == Config()


def test_load_config_from_yaml(tmp_path: Path) -> None:
    config_file = tmp_path / "config.yaml"
    config_file.write_text(
        "browser: firefox\nheadless: true\nwindow_width: 1024\nwindow_height: 768\n",
        encoding="utf-8",
    )
    config = load_config(config_file)
    assert config.browser == "firefox"
    assert config.headless is True
    assert config.window_width == 1024


def test_load_config_ignores_unknown_keys(tmp_path: Path) -> None:
    config_file = tmp_path / "config.yaml"
    config_file.write_text("browser: chrome\nsome_future_unknown_key: 123\n", encoding="utf-8")
    config = load_config(config_file)  # should not raise
    assert config.browser == "chrome"
