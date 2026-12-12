import os
import allure
import pytest
from allure_commons.types import AttachmentType
from appium.options.android import UiAutomator2Options
from appium import webdriver


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture(scope="function")
def appium_driver():
    caps = {
        "deviceName": os.getenv("APPIUM_DEVICE_NAME", "Android"),
        "platformName": "Android",
        "automationName": "UiAutomator2",
        "appActivity": "com.goibibo.common.HomeActivity",
        "appPackage": "com.goibibo",
        "noReset": True,
    }
    udid = os.getenv("APPIUM_DEVICE_UDID")
    if udid:
        caps["udid"] = udid
    options = UiAutomator2Options().load_capabilities(caps)
    driver = webdriver.Remote(
        os.getenv("APPIUM_SERVER_URL", "http://127.0.0.1:4723/wd/hub"),
        options=options,
    )
    try:
        driver.implicitly_wait(5)
        yield driver
    finally:
        driver.quit()


@pytest.fixture()
def log_on_failure(request, appium_driver):
    yield
    report = getattr(request.node, "rep_call", None)
    if report and report.failed and os.getenv("ATTACH_FAILURE_SCREENSHOTS", "").lower() == "true":
        try:
            allure.attach(appium_driver.get_screenshot_as_png(), name="screenshot", attachment_type=AttachmentType.PNG)
        except Exception:
            # Do not mask the original test failure.
            pass
