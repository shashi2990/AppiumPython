"""Pure, device-independent configuration for the Android Appium fixture."""
from dataclasses import dataclass
import math
import os
from typing import Mapping, Optional
from urllib.parse import urlsplit


@dataclass
class AppiumSettings:
    server_url: str
    capabilities: dict
    implicit_wait_seconds: float


def load_settings(env: Optional[Mapping[str, str]] = None) -> AppiumSettings:
    env = os.environ if env is None else env

    def nonempty(key, default):
        value = env.get(key, default).strip()
        if not value:
            raise ValueError(f"{key} must not be blank")
        return value

    server_url = nonempty("APPIUM_SERVER_URL", "http://127.0.0.1:4723/wd/hub")
    try:
        parsed = urlsplit(server_url)
        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            raise ValueError
        # Accessing the port also validates malformed/out-of-range ports.
        parsed.port
    except ValueError:
        raise ValueError("APPIUM_SERVER_URL must be a valid HTTP(S) URL") from None

    if ("APPIUM_APP_PACKAGE" in env) != ("APPIUM_APP_ACTIVITY" in env):
        raise ValueError("Set APPIUM_APP_PACKAGE and APPIUM_APP_ACTIVITY together")
    reset = env.get("APPIUM_NO_RESET", "true").strip().lower()
    if reset not in ("true", "false"):
        raise ValueError("APPIUM_NO_RESET must be true or false")
    try:
        wait = float(env.get("APPIUM_IMPLICIT_WAIT_SECONDS", "5"))
        if not math.isfinite(wait) or wait < 0:
            raise ValueError
    except ValueError:
        raise ValueError("APPIUM_IMPLICIT_WAIT_SECONDS must be finite and non-negative") from None

    caps = {
        "deviceName": nonempty("APPIUM_DEVICE_NAME", "Android"),
        "platformName": "Android",
        "automationName": "UiAutomator2",
        "appActivity": nonempty("APPIUM_APP_ACTIVITY", "com.goibibo.common.HomeActivity"),
        "appPackage": nonempty("APPIUM_APP_PACKAGE", "com.goibibo"),
        "noReset": reset == "true",
    }
    udid = env.get("APPIUM_DEVICE_UDID", "").strip()
    if udid:
        caps["udid"] = udid
    return AppiumSettings(server_url, caps, wait)
