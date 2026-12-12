# Appium Python mobile automation

Android Page Object Model using Appium, Selenium, Pytest and Allure. The current scenarios require a dedicated test device with the app installed and an authorized test environment.

## Setup

Install dependencies from requirements.txt, configure Appium and UiAutomator2, and set APPIUM_DEVICE_UDID (optional for a single device), APPIUM_DEVICE_NAME and APPIUM_SERVER_URL as needed. The existing default URL retains the /wd/hub base path; configure the server accordingly or override the URL.

Run from the repository root: `python -m pytest TestCases`.

Failure screenshots are disabled by default; enable ATTACH_FAILURE_SCREENSHOTS=true only when safe to collect and store. Review the Excel fixture and historical files for confidential test data. PR CI compiles Python source only; device execution, test assertions and dependency security need separate verification.
