from configparser import ConfigParser
from pathlib import Path


_CONFIG_PATH = Path(__file__).resolve().parents[1] / "ConfigurationData" / "conf.ini"


def read_config(section, key):
    config = ConfigParser()
    with _CONFIG_PATH.open(encoding="utf-8-sig") as config_file:
        config.read_file(config_file)
    return config.get(section, key)
