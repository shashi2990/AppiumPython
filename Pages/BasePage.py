import logging

from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from Utilities import configReader

log = logging.getLogger(__name__)

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def _locator(self, locator):
        for suffix, strategy in (("_XPATH", AppiumBy.XPATH), ("_ID", AppiumBy.ID),
                                 ("_ACCESSIBILITYID", AppiumBy.ACCESSIBILITY_ID)):
            if locator.endswith(suffix):
                return strategy, configReader.read_config("locators", locator)
        raise ValueError(f"Unsupported locator: {locator}")

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(self._locator(locator)))
        element.click()
        return element

    def type(self, locator, value):
        element = self.wait.until(EC.visibility_of_element_located(self._locator(locator)))
        element.clear()
        element.send_keys(value)
        return element

    def getText(self, locator, text=None):
        return self.wait.until(EC.visibility_of_element_located(self._locator(locator))).text

    def clickIndex(self, locator, index):
        if index < 0:
            raise ValueError("Element index must be non-negative")
        def ready(driver):
            elements = driver.find_elements(*self._locator(locator))
            return elements[index] if len(elements) > index and elements[index].is_displayed() and elements[index].is_enabled() else False
        element = self.wait.until(ready)
        element.click()
        return element
