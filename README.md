# Appium Python mobile automation

Android Page Object Model using Appium, Selenium, Pytest and Allure. The current scenarios require a dedicated test device with the app installed and an authorized test environment.

## Setup

Install dependencies from requirements.txt, configure Appium and UiAutomator2, and set APPIUM_DEVICE_UDID (optional for a single device), APPIUM_DEVICE_NAME and APPIUM_SERVER_URL as needed. The existing default URL retains the /wd/hub base path; configure the server accordingly or override the URL.

Run from the repository root: `python -m pytest TestCases`.

Failure screenshots are disabled by default; enable ATTACH_FAILURE_SCREENSHOTS=true only when safe to collect and store. Review the Excel fixture and historical files for confidential test data. PR CI compiles Python source only; device execution, test assertions and dependency security need separate verification.

## Configurable Android session

The default capabilities are unchanged. Override settings before running the fixture:

| Environment variable | Default | Purpose |
| --- | --- | --- |
| APPIUM_SERVER_URL | http://127.0.0.1:4723/wd/hub | Appium endpoint; use the matching base path |
| APPIUM_DEVICE_NAME | Android | Device display name |
| APPIUM_DEVICE_UDID | unset | Select a specific device or emulator |
| APPIUM_APP_PACKAGE | com.goibibo | Installed app package |
| APPIUM_APP_ACTIVITY | com.goibibo.common.HomeActivity | Launch activity |
| APPIUM_NO_RESET | true | Preserve app data; false permits reset |
| APPIUM_IMPLICIT_WAIT_SECONDS | 5 | Non-negative implicit wait in seconds |

Supply both app package and activity when overriding the application. Changing the app capabilities alone does not make the existing Goibibo page objects compatible with another app; update locators and scenarios as required. Use only authorized test apps and devices.

Run the configuration regression suite without an Appium server or dependencies:

    python -m unittest discover -s offline_tests -v

The Appium configuration validation workflow runs these offline checks and uploads the execution log. Actual device execution remains separate.
