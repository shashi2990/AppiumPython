"""Device-independent tests: no Appium server, credentials, or phone needed."""
import unittest

from appium_config import load_settings


class AppiumConfigTests(unittest.TestCase):
    def test_defaults_preserve_existing_fixture_behavior(self):
        settings = load_settings({})
        self.assertEqual(settings.server_url, "http://127.0.0.1:4723/wd/hub")
        self.assertEqual(settings.implicit_wait_seconds, 5)
        self.assertEqual(settings.capabilities, {
            "deviceName": "Android",
            "platformName": "Android",
            "automationName": "UiAutomator2",
            "appActivity": "com.goibibo.common.HomeActivity",
            "appPackage": "com.goibibo",
            "noReset": True,
        })

    def test_custom_device_app_and_timeout(self):
        settings = load_settings({
            "APPIUM_SERVER_URL": "http://localhost:4723",
            "APPIUM_DEVICE_NAME": "Test device",
            "APPIUM_DEVICE_UDID": "emulator-5554",
            "APPIUM_APP_PACKAGE": "com.example.demo",
            "APPIUM_APP_ACTIVITY": ".MainActivity",
            "APPIUM_NO_RESET": "false",
            "APPIUM_IMPLICIT_WAIT_SECONDS": "0",
        })
        self.assertEqual(settings.server_url, "http://localhost:4723")
        self.assertEqual(settings.implicit_wait_seconds, 0)
        self.assertEqual(settings.capabilities["deviceName"], "Test device")
        self.assertEqual(settings.capabilities["udid"], "emulator-5554")
        self.assertEqual(settings.capabilities["appPackage"], "com.example.demo")
        self.assertEqual(settings.capabilities["appActivity"], ".MainActivity")
        self.assertIs(settings.capabilities["noReset"], False)

    def test_blank_optional_udid_is_omitted(self):
        self.assertNotIn("udid", load_settings({"APPIUM_DEVICE_UDID": " "}).capabilities)

    def test_application_overrides_must_be_paired(self):
        for env in ({"APPIUM_APP_PACKAGE": "com.example.demo"},
                    {"APPIUM_APP_ACTIVITY": ".MainActivity"},
                    {"APPIUM_APP_PACKAGE": "", "APPIUM_APP_ACTIVITY": ".MainActivity"}):
            with self.subTest(env=env), self.assertRaises(ValueError):
                load_settings(env)

    def test_invalid_settings_fail_before_connecting_to_appium(self):
        for key, values in (
            ("APPIUM_DEVICE_NAME", [""]),
            ("APPIUM_SERVER_URL", ["", "localhost:4723", "ftp://localhost", "http://"]),
            ("APPIUM_NO_RESET", ["yes", "", "unknown"]),
            ("APPIUM_IMPLICIT_WAIT_SECONDS", ["-1", "NaN", "inf", "not-a-number"]),
        ):
            for value in values:
                with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                    load_settings({key: value})

    def test_environment_inputs_do_not_leak_between_settings(self):
        first = load_settings({"APPIUM_DEVICE_UDID": "emulator-5554"})
        first.capabilities["deviceName"] = "Changed"
        second = load_settings({})
        self.assertEqual(second.capabilities["deviceName"], "Android")
        self.assertNotIn("udid", second.capabilities)
