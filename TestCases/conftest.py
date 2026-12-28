import os
import allure
import pytest
from allure_commons.types import AttachmentType
from appium.options.android import UiAutomator2Options
from appium import webdriver
from appium_config import load_settings


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture(scope="function")
def appium_driver():
    settings = load_settings()
    options = UiAutomator2Options().load_capabilities(settings.capabilities)
    driver = webdriver.Remote(settings.server_url, options=options)
    try:
        driver.implicitly_wait(settings.implicit_wait_seconds)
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
