"""Device-independent regression tests for INI configuration loading."""
from configparser import NoOptionError, NoSectionError
from pathlib import Path

import pytest

from Utilities import configReader


@pytest.fixture
def config_file(tmp_path, monkeypatch):
    path = tmp_path / "conf.ini"
    path.write_text("[device]\nplatform = Android\n", encoding="utf-8-sig")
    monkeypatch.setattr(configReader, "_CONFIG_PATH", path)
    return path


def test_reads_utf8_bom_from_different_working_directory(config_file, tmp_path, monkeypatch):
    other = tmp_path / "other"
    other.mkdir()
    monkeypatch.chdir(other)
    assert configReader.read_config("device", "platform") == "Android"


def test_missing_file_raises(config_file):
    config_file.unlink()
    with pytest.raises(FileNotFoundError):
        configReader.read_config("device", "platform")


def test_missing_section_raises(config_file):
    with pytest.raises(NoSectionError):
        configReader.read_config("unknown", "platform")


def test_missing_option_raises(config_file):
    with pytest.raises(NoOptionError):
        configReader.read_config("device", "unknown")


def test_default_path_is_anchored_to_repository():
    assert configReader._CONFIG_PATH == (
        Path(configReader.__file__).resolve().parents[1]
        / "ConfigurationData" / "conf.ini"
    )
